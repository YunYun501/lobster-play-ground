    def update(self):
        if self.paused or self.game_over:
            return
        
        # Update game time
        self.game_time += 1/60 * self.game_speed
        
        # Update buildings
        for building in self.buildings:
            building.update()
        
        # Update units
        for unit in self.units:
            unit.update()
        
        # Update enemy units
        for enemy in self.enemy_units:
            enemy.update()
        
        # Update projectiles
        for proj in self.projectiles[:]:
            proj.update()
            if not proj.is_alive():
                self.projectiles.remove(proj)
        
        # Update particles
        for particle in self.particles[:]:
            particle.update()
            if not particle.is_alive():
                self.particles.remove(particle)
        
        # Check combat
        self.check_combat()
        
        # Spawn enemy waves
        self.spawn_enemy_waves()
        
        # Check game state
        self.check_game_state()
        
        # Update button states
        self.update_button_states()
    
    def check_combat(self):
        # Player units vs enemy units
        for unit in self.units:
            if not unit.is_alive():
                continue
            
            # Find enemies in range
            for enemy in self.enemy_units:
                if not enemy.is_alive():
                    continue
                
                dx = unit.x - enemy.x
                dy = unit.y - enemy.y
                distance = math.sqrt(dx * dx + dy * dy)
                
                if distance < unit.range + enemy.radius:
                    if not unit.target or (isinstance(unit.target, Unit) and not unit.target.is_alive()):
                        unit.attack(enemy)
                    
                    # Auto-attack if in range
                    if unit.cooldown <= 0 and unit.damage > 0:
                        # Create projectile for ranged attacks
                        if unit.range > 30:
                            self.projectiles.append(Projectile(
                                unit.x, unit.y, enemy.x, enemy.y, (255, 0, 0)
                            ))
                        
                        enemy.take_damage(unit.damage)
                        unit.cooldown = unit.attack_speed
                        
                        if not enemy.is_alive():
                            # Reward for killing enemy
                            self.minerals += 30
                            self.gas += 15
                            
                            # Create death particles
                            for _ in range(15):
                                self.particles.append(Particle(
                                    enemy.x + random.uniform(-10, 10),
                                    enemy.y + random.uniform(-10, 10),
                                    (255, 0, 0),
                                    3
                                ))
            
            # Attack enemy base
            dx = unit.x - self.enemy_base_x
            dy = unit.y - self.enemy_base_y
            if abs(dx) < unit.range + 50 and abs(dy) < unit.range + 40:
                if unit.cooldown <= 0 and unit.damage > 0:
                    self.enemy_base_health -= unit.damage
                    unit.cooldown = unit.attack_speed
                    
                    # Create hit particles
                    for _ in range(5):
                        self.particles.append(Particle(
                            self.enemy_base_x + random.uniform(-20, 20),
                            self.enemy_base_y + random.uniform(-15, 15),
                            (255, 0, 0),
                            4
                        ))
        
        # Enemy units vs player units and base
        for enemy in self.enemy_units:
            if not enemy.is_alive():
                continue
            
            # Find closest player unit
            closest_unit = None
            closest_distance = float('inf')
            
            for unit in self.units:
                if not unit.is_alive():
                    continue
                
                dx = enemy.x - unit.x
                dy = enemy.y - unit.y
                distance = math.sqrt(dx * dx + dy * dy)
                
                if distance < closest_distance:
                    closest_distance = distance
                    closest_unit = unit
            
            # Attack if in range
            if closest_unit and closest_distance < enemy.range + closest_unit.radius:
                if enemy.cooldown <= 0:
                    # Create projectile for ranged attacks
                    if enemy.range > 30:
                        self.projectiles.append(Projectile(
                            enemy.x, enemy.y, closest_unit.x, closest_unit.y, (204, 0, 0)
                        ))
                    
                    closest_unit.take_damage(enemy.damage)
                    enemy.cooldown = enemy.attack_speed
                    
                    if not closest_unit.is_alive():
                        # Create death particles
                        for _ in range(10):
                            self.particles.append(Particle(
                                closest_unit.x + random.uniform(-10, 10),
                                closest_unit.y + random.uniform(-10, 10),
                                (204, 0, 0),
                                3
                            ))
            else:
                # Move toward player base
                dx = self.player_base_x - enemy.x
                dy = self.player_base_y - enemy.y
                distance = math.sqrt(dx * dx + dy * dy)
                
                if distance < enemy.range + 50:
                    if enemy.cooldown <= 0:
                        self.player_base_health -= enemy.damage
                        enemy.cooldown = enemy.attack_speed
                        
                        # Create hit particles
                        for _ in range(5):
                            self.particles.append(Particle(
                                self.player_base_x + random.uniform(-20, 20),
                                self.player_base_y + random.uniform(-15, 15),
                                (204, 0, 0),
                                4
                            ))
        
        # Clean up dead units
        self.units = [unit for unit in self.units if unit.is_alive()]
        self.enemy_units = [enemy for enemy in self.enemy_units if enemy.is_alive()]
        self.selected_units = [unit for unit in self.selected_units if unit.is_alive()]
    
    def spawn_enemy_waves(self):
        current_time = pygame.time.get_ticks()
        
        if current_time - self.last_wave_time > self.wave_interval / self.game_speed:
            self.wave_number += 1
            self.last_wave_time = current_time
            
            wave_size = 4 + self.wave_number * 2
            
            for i in range(wave_size):
                angle = random.uniform(0, math.pi * 2)
                distance = 200 + random.uniform(0, 100)
                x = self.enemy_base_x + math.cos(angle) * distance
                y = self.enemy_base_y + math.sin(angle) * distance
                
                # Spawn different enemy types based on wave number
                rand = random.random()
                
                if self.wave_number >= 5 and rand < 0.2:
                    enemy_type = UnitType.ENEMY_WRAITH
                elif self.wave_number >= 3 and rand < 0.4:
                    enemy_type = UnitType.ENEMY_TANK
                elif self.wave_number >= 2 and rand < 0.7:
                    enemy_type = UnitType.ENEMY_MARINE
                else:
                    enemy_type = UnitType.ENEMY_WORKER
                
                enemy = Unit(x, y, enemy_type, self)
                
                # Set target to player base with some variation
                target_x = self.player_base_x + random.uniform(-100, 100)
                target_y = self.player_base_y + random.uniform(-100, 100)
                enemy.move_to(target_x, target_y)
                self.enemy_units.append(enemy)
            
            print(f"Wave {self.wave_number} incoming! {wave_size} enemies")
    
    def check_game_state(self):
        if self.player_base_health <= 0:
            self.game_over = True
            self.victory = False
            print("Game Over! Your base was destroyed!")
        elif self.enemy_base_health <= 0:
            self.game_over = True
            self.victory = True
            print("Victory! You destroyed the enemy base!")
    
    def update_button_states(self):
        # Update button tooltips and disabled states
        for button in self.buttons:
            button.update_tooltip(self)
            
            # Check if button should be disabled
            if button.cost_minerals > 0 or button.cost_gas > 0:
                can_afford = (self.minerals >= button.cost_minerals and 
                             self.gas >= button.cost_gas)
                
                # Check supply for unit buttons
                if button.cost_supply > 0:
                    can_afford = can_afford and (self.supply + button.cost_supply <= self.max_supply)
                
                button.disabled = not can_afford
            
            # Special cases
            if button.text == "💉 Stim Pack" and self.research['stim']:
                button.disabled = True
                button.text = "💉 Researched"
    
    def draw(self):
        # Clear screen
        self.screen.fill(DARK_BLUE)
        
        # Draw grid
        for x in range(0, self.world_width, 50):
            screen_x = int(x - self.camera_x)
            if 0 <= screen_x <= SCREEN_WIDTH:
                pygame.draw.line(self.screen, GRID_COLOR, (screen_x, 0), (screen_x, SCREEN_HEIGHT), 1)
        
        for y in range(0, self.world_height, 50):
            screen_y = int(y - self.camera_y)
            if 0 <= screen_y <= SCREEN_HEIGHT:
                pygame.draw.line(self.screen, GRID_COLOR, (0, screen_y), (SCREEN_WIDTH, screen_y), 1)
        
        # Draw resources
        for resource in self.resources:
            resource.draw(self.screen, self.camera_x, self.camera_y)
        
        # Draw player base
        self.draw_base(self.player_base_x, self.player_base_y, 
                      self.player_base_health, self.player_base_max_health,
                      PLAYER_BASE_COLOR, "Player Base")
        
        # Draw enemy base
        self.draw_base(self.enemy_base_x, self.enemy_base_y,
                      self.enemy_base_health, self.enemy_base_max_health,
                      ENEMY_BASE_COLOR, "Enemy Base")
        
        # Draw buildings
        for building in self.buildings:
            building.draw(self.screen, self.camera_x, self.camera_y)
        
        # Draw projectiles
        for proj in self.projectiles:
            proj.draw(self.screen, self.camera_x, self.camera_y)
        
        # Draw particles
        for particle in self.particles:
            particle.draw(self.screen, self.camera_x, self.camera_y)
        
        # Draw units
        for unit in self.units:
            unit.draw(self.screen, self.camera_x, self.camera_y)
        
        # Draw enemy units
        for enemy in self.enemy_units:
            enemy.draw(self.screen, self.camera_x, self.camera_y)
        
        # Draw selection box
        if self.selection_box:
            x, y, w, h = self.selection_box
            screen_x = int(x - self.camera_x)
            screen_y = int(y - self.camera_y)
            
            # Draw dashed selection box
            dash_length = 5
            gap_length = 5
            
            # Top line
            for i in range(0, int(w), dash_length + gap_length):
                start_x = screen_x + i
                end_x = min(screen_x + i + dash_length, screen_x + w)
                pygame.draw.line(self.screen, SELECTION_COLOR, 
                               (start_x, screen_y), (end_x, screen_y), 2)
            
            # Bottom line
            for i in range(0, int(w), dash_length + gap_length):
                start_x = screen_x + i
                end_x = min(screen_x + i + dash_length, screen_x + w)
                pygame.draw.line(self.screen, SELECTION_COLOR,
                               (start_x, screen_y + h), (end_x, screen_y + h), 2)
            
            # Left line
            for i in range(0, int(h), dash_length + gap_length):
                start_y = screen_y + i
                end_y = min(screen_y + i + dash_length, screen_y + h)
                pygame.draw.line(self.screen, SELECTION_COLOR,
                               (screen_x, start_y), (screen_x, end_y), 2)
            
            # Right line
            for i in range(0, int(h), dash_length + gap_length):
                start_y = screen_y + i
                end_y = min(screen_y + i + dash_length, screen_y + h)
                pygame.draw.line(self.screen, SELECTION_COLOR,
                               (screen_x + w, start_y), (screen_x + w, end_y), 2)
        
        # Draw UI
        self.draw_ui()
        
        # Draw game over screen
        if self.game_over:
            self.draw_game_over()
        
        # Update display
        pygame.display.flip()
    
    def draw_base(self, x: float, y: float, health: float, max_health: float, color: Tuple[int, int, int], name: str):
        screen_x = int(x - self.camera_x)
        screen_y = int(y - self.camera_y)
        
        # Draw base rectangle
        width = 100
        height = 80
        rect = pygame.Rect(
            screen_x - width // 2,
            screen_y - height // 2,
            width,
            height
        )
        pygame.draw.rect(self.screen, color, rect)
        
        # Draw health bar
        health_percent = health / max_health
        health_bar_width = width
        health_bar_height = 8
        health_bar_x = screen_x - width // 2
        health_bar_y = screen_y - height // 2 - 15
        
        # Background
        pygame.draw.rect(self.screen, HEALTH_BAR_BG,
                        (health_bar_x, health_bar_y, health_bar_width, health_bar_height))
        
        # Health
        health_color = HEALTH_BAR_GOOD if health_percent > 0.5 else HEALTH_BAR_MEDIUM if health_percent > 0.25 else HEALTH_BAR_BAD
        pygame.draw.rect(self.screen, health_color,
                        (health_bar_x, health_bar_y, int(health_bar_width * health_percent), health_bar_height))
        
        # Draw name
        name_text = self.font_small.render(name, True, TEXT_COLOR)
        name_rect = name_text.get_rect(center=(screen_x, screen_y + height // 2 + 20))
        self.screen.blit(name_text, name_rect)
    
    def draw_ui(self):
        # Draw UI background
        ui_height = 80
        ui_surface = pygame.Surface((SCREEN_WIDTH, ui_height), pygame.SRCALPHA)
        ui_surface.fill(UI_BG)
        self.screen.blit(ui_surface, (0, 0))
        
        # Draw resources
        resources_x = 20
        resources_y = 20
        
        # Minerals
        mineral_text = self.font_medium.render(f"⛏️ {int(self.minerals)}", True, MINERAL_COLOR)
        self.screen.blit(mineral_text, (resources_x, resources_y))
        
        # Gas
        gas_text = self.font_medium.render(f"💨 {int(self.gas)}", True, GAS_COLOR)
        self.screen.blit(gas_text, (resources_x + 150, resources_y))
        
        # Supply
        supply_text = self.font_medium.render(f"👥 {self.supply}/{self.max_supply}", True, (255, 204, 0))
        self.screen.blit(supply_text, (resources_x + 300, resources_y))
        
        # Wave number
        wave_text = self.font_medium.render(f"🌊 Wave: {self.wave_number}", True, TEXT_COLOR)
        self.screen.blit(wave_text, (resources_x + 450, resources_y))
        
        # Game time
        time_text = self.font_medium.render(f"⏱️ {int(self.game_time // 60)}:{int(self.game_time % 60):02d}", True, TEXT_COLOR)
        self.screen.blit(time_text, (resources_x + 650, resources_y))
        
        # Draw buttons
        for button in self.buttons:
            button.draw(self.screen)
        
        # Draw selected units info
        if self.selected_units:
            selected_text = self.font_small.render(f"Selected: {len(self.selected_units)} units", True, SELECTION_COLOR)
            self.screen.blit(selected_text, (SCREEN_WIDTH - 200, 20))
    
    def draw_game_over(self):
        # Draw semi-transparent overlay
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 200))
        self.screen.blit(overlay, (0, 0))
        
        # Draw game over text
        if self.victory:
            title = "VICTORY!"
            subtitle = "You destroyed the enemy base!"
            color = (255, 204, 0)
        else:
            title = "GAME OVER"
            subtitle = "Your base was destroyed!"
            color = (204, 0, 0)
        
        title_text = self.font_large.render(title, True, color)
        title_rect = title_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 50))
        self.screen.blit(title_text, title_rect)
        
        subtitle_text = self.font_medium.render(subtitle, True, TEXT_COLOR)
        subtitle_rect = subtitle_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 20))
        self.screen.blit(subtitle_text, subtitle_rect)
        
        # Draw restart instructions
        restart_text = self.font_small.render("Press R to restart or ESC to quit", True, TEXT_COLOR)
        restart_rect = restart_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 80))
        self.screen.blit(restart_text, restart_rect)
    
    def run(self):
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)
        
        pygame.quit()
        sys.exit()

# Main entry point
if __name__ == "__main__":
    game = Game()
    game.run()