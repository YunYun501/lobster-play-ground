class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("StarCraft-like RTS Game - PyGame")
        self.clock = pygame.time.Clock()
        self.running = True
        self.paused = False
        self.game_over = False
        self.victory = False
        
        # Game state
        self.minerals = 200
        self.gas = 100
        self.supply = 0
        self.max_supply = 30
        self.wave_number = 0
        self.game_time = 0
        self.game_speed = 1.0
        
        # Research
        self.research = {
            'attack': 0,
            'armor': 0,
            'stim': False
        }
        
        # Camera
        self.camera_x = 0
        self.camera_y = 0
        self.camera_speed = 20
        
        # World bounds
        self.world_width = 2000
        self.world_height = 1500
        
        # Player base position
        self.player_base_x = 200
        self.player_base_y = 400
        self.player_base_health = 1500
        self.player_base_max_health = 1500
        
        # Enemy base position
        self.enemy_base_x = 1800
        self.enemy_base_y = 400
        self.enemy_base_health = 2000
        self.enemy_base_max_health = 2000
        
        # Game objects
        self.resources = []
        self.units = []
        self.enemy_units = []
        self.buildings = []
        
        # Building references
        self.barracks = None
        self.factory = None
        self.starport = None
        
        # Selection
        self.selected_units = []
        self.selection_start = None
        self.selection_box = None
        
        # UI Buttons
        self.buttons = []
        self.create_buttons()
        
        # Initialize game
        self.init_resources()
        self.spawn_initial_units()
        
        # Start enemy waves
        self.last_wave_time = 0
        self.wave_interval = 45000  # 45 seconds in milliseconds
        
        # Fonts
        self.font_large = pygame.font.Font(None, 48)
        self.font_medium = pygame.font.Font(None, 32)
        self.font_small = pygame.font.Font(None, 24)
        self.font_tiny = pygame.font.Font(None, 18)
    
    def create_buttons(self):
        button_width = 120
        button_height = 40
        button_margin = 10
        
        # Unit buttons (left panel)
        x = 10
        y = 100
        
        self.buttons.append(Button(x, y, button_width, button_height, "Worker", 50, 0, 1))
        y += button_height + button_margin
        
        self.buttons.append(Button(x, y, button_width, button_height, "Marine", 100, 0, 1))
        y += button_height + button_margin
        
        self.buttons.append(Button(x, y, button_width, button_height, "Tank", 150, 50, 2))
        y += button_height + button_margin
        
        self.buttons.append(Button(x, y, button_width, button_height, "Medic", 75, 25, 1))
        y += button_height + button_margin
        
        self.buttons.append(Button(x, y, button_width, button_height, "Wraith", 200, 100, 2))
        y += button_height + button_margin * 2
        
        # Building buttons (middle panel)
        x = 140
        y = 100
        
        self.buttons.append(Button(x, y, button_width, button_height, "Barracks", 150, 0))
        y += button_height + button_margin
        
        self.buttons.append(Button(x, y, button_width, button_height, "Factory", 200, 100))
        y += button_height + button_margin
        
        self.buttons.append(Button(x, y, button_width, button_height, "Starport", 300, 200))
        y += button_height + button_margin * 2
        
        # Upgrade buttons (right panel)
        x = 270
        y = 100
        
        self.buttons.append(Button(x, y, button_width, button_height, "Attack +1", 200, 100))
        y += button_height + button_margin
        
        self.buttons.append(Button(x, y, button_width, button_height, "Armor +1", 150, 75))
        y += button_height + button_margin
        
        self.buttons.append(Button(x, y, button_width, button_height, "Stim Pack", 100, 100))
        y += button_height + button_margin
        
        # Game control buttons
        x = 400
        y = 100
        
        self.pause_button = Button(x, y, button_width, button_height, "Pause")
        self.buttons.append(self.pause_button)
        y += button_height + button_margin
        
        self.speed_button = Button(x, y, button_width, button_height, "Speed: 1.0x")
        self.buttons.append(self.speed_button)
        y += button_height + button_margin
        
        self.sound_button = Button(x, y, button_width, button_height, "Sound")
        self.buttons.append(self.sound_button)
    
    def init_resources(self):
        # Create mineral patches
        for i in range(6):
            self.resources.append(Resource(
                300 + i * 250,
                150 + random.uniform(0, 300),
                "mineral",
                1500
            ))
        
        # Create gas geysers
        for i in range(3):
            self.resources.append(Resource(
                400 + i * 400,
                700,
                "gas",
                750
            ))
    
    def spawn_initial_units(self):
        # Spawn initial workers
        for i in range(4):
            self.units.append(Unit(
                self.player_base_x + 100 + i * 40,
                self.player_base_y + i * 20,
                "worker",
                self
            ))
        
        # Spawn initial marines for defense
        for i in range(3):
            self.units.append(Unit(
                self.player_base_x + 150 + i * 60,
                self.player_base_y - 50,
                "marine",
                self
            ))
        
        # Initial enemy units
        for i in range(2):
            self.enemy_units.append(Unit(
                self.enemy_base_x - 100 - i * 80,
                self.enemy_base_y + i * 40,
                "enemy",
                self
            ))
    
    def screen_to_world(self, screen_x, screen_y):
        return (screen_x + self.camera_x, screen_y + self.camera_y)
    
    def world_to_screen(self, world_x, world_y):
        return (world_x - self.camera_x, world_y - self.camera_y)
    
    def handle_events(self):
        mouse_pos = pygame.mouse.get_pos()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            
            elif event.type == pygame.KEYDOWN:
                self.handle_keydown(event)
            
            elif event.type == pygame.MOUSEBUTTONDOWN:
                self.handle_mouse_down(event, mouse_pos)
            
            elif event.type == pygame.MOUSEBUTTONUP:
                self.handle_mouse_up(event, mouse_pos)
            
            elif event.type == pygame.MOUSEMOTION:
                self.handle_mouse_motion(event, mouse_pos)
    
    def handle_keydown(self, event):
        if event.key == pygame.K_ESCAPE:
            self.running = False
        
        elif event.key == pygame.K_p:
            self.toggle_pause()
        
        elif event.key == pygame.K_PLUS or event.key == pygame.K_EQUALS:
            self.game_speed = min(3.0, self.game_speed + 0.5)
            self.speed_button.text = f"Speed: {self.game_speed}x"
        
        elif event.key == pygame.K_MINUS:
            self.game_speed = max(0.5, self.game_speed - 0.5)
            self.speed_button.text = f"Speed: {self.game_speed}x"
        
        elif event.key == pygame.K_SPACE:
            # Center camera on base
            self.camera_x = self.player_base_x - SCREEN_WIDTH // 2
            self.camera_y = self.player_base_y - SCREEN_HEIGHT // 2
        
        # Number keys for unit selection
        elif pygame.K_1 <= event.key <= pygame.K_5:
            unit_types = ["worker", "marine", "tank", "medic", "wraith"]
            unit_type = unit_types[event.key - pygame.K_1]
            
            # Deselect all
            for unit in self.selected_units:
                unit.selected = False
            self.selected_units.clear()
            
            # Select units of this type
            for unit in self.units:
                if unit.type == unit_type:
                    unit.selected = True
                    self.selected_units.append(unit)
    
    def handle_mouse_down(self, event, mouse_pos):
        world_pos = self.screen_to_world(mouse_pos[0], mouse_pos[1])
        
        if event.button == 1:  # Left click
            # Check if clicking on a button
            button_clicked = False
            for button in self.buttons:
                if button.check_hover(mouse_pos) and not button.disabled:
                    button_clicked = True
                    self.handle_button_click(button)
                    break
            
            if not button_clicked:
                # Start selection box
                self.selection_start = world_pos
                self.selection_box = (world_pos[0], world_pos[1], 0, 0)
                
                # Deselect all units if not shift clicking
                if not pygame.key.get_mods() & pygame.KMOD_SHIFT:
                    for unit in self.selected_units:
                        unit.selected = False
                    self.selected_units.clear()
        
        elif event.button == 3:  # Right click
            if self.selected_units:
                # Check if clicking on enemy
                target = None
                for enemy in self.enemy_units:
                    dx = world_pos[0] - enemy.x
                    dy = world_pos[1] - enemy.y
                    distance = math.sqrt(dx * dx + dy * dy)
                    
                    if distance <= enemy.radius:
                        target = enemy
                        break
                
                # Check if clicking on enemy base
                if not target:
                    dx = world_pos[0] - self.enemy_base_x
                    dy = world_pos[1] - self.enemy_base_y
                    if abs(dx) < 50 and abs(dy) < 40:
                        target = "enemy_base"
                
                # Check if clicking on resource
                if not target:
                    for resource in self.resources:
                        dx = world_pos[0] - resource.x
                        dy = world_pos[1] - resource.y
                        distance = math.sqrt(dx * dx + dy * dy)
                        
                        if distance <= resource.radius:
                            target = resource
                            break
                
                if target:
                    # Attack enemy or enemy base
                    if target == "enemy_base":
                        for unit in self.selected_units:
                            unit.attack("enemy_base")
                    elif isinstance(target, Unit):
                        for unit in self.selected_units:
                            unit.attack(target)
                    elif isinstance(target, Resource):
                        # Workers gather resources
                        for unit in self.selected_units:
                            if unit.type == "worker":
                                unit.gather(target)
                else:
                    # Move to location
                    for unit in self.selected_units:
                        unit.move_to(world_pos[0], world_pos[1])
    
    def handle_mouse_up(self, event, mouse_pos):
        if event.button == 1 and self.selection_box:  # Left click release
            world_pos = self.screen_to_world(mouse_pos[0], mouse_pos[1])
            
            # Update selection box
            x1, y1 = self.selection_start
            x2, y2 = world_pos
            left = min(x1, x2)
            right = max(x1, x2)
            top = min(y1, y2)
            bottom = max(y1, y2)
            
            # Select units in box
            for unit in self.units:
                if (left <= unit.x <= right and top <= unit.y <= bottom):
                    if not unit.selected:
                        unit.selected = True
                        self.selected_units.append(unit)
            
            self.selection_box = None
            self.selection_start = None
    
    def handle_mouse_motion(self, event, mouse_pos):
        # Update button hover states
        for button in self.buttons:
            button.check_hover(mouse_pos)
        
        # Update selection box
        if self.selection_box:
            world_pos = self.screen_to_world(mouse_pos[0], mouse_pos[1])
            x1, y1 = self.selection_start
            x2, y2 = world_pos
            self.selection_box = (min(x1, x2), min(y1, y2), abs(x2 - x1), abs(y2 - y1))
        
        # Edge scrolling
        edge_margin = 50
        scroll_speed = 15
        
        if mouse_pos[0] < edge_margin:
            self.camera_x = max(0, self.camera_x - scroll_speed)
        elif mouse_pos[0] > SCREEN_WIDTH - edge_margin:
            self.camera_x = min(self.world_width - SCREEN_WIDTH, self.camera_x + scroll_speed)
        
        if mouse_pos[1] < edge_margin:
            self.camera_y = max(0, self.camera_y - scroll_speed)
        elif mouse_pos[1] > SCREEN_HEIGHT - edge_margin:
            self.camera_y = min(self.world_height - SCREEN_HEIGHT, self.camera_y + scroll_speed)
    
    def handle_button_click(self, button):
        if button.text == "Worker":
            self.build_unit("worker")
        elif button.text == "Marine":
            self.build_unit("marine")
        elif button.text == "Tank":
            self.build_unit("tank")
        elif button.text == "Medic":
            self.build_unit("medic")
        elif button.text == "Wraith":
            self.build_unit("wraith")
        elif button.text == "Barracks":
            self.build_building("barracks")
        elif button.text == "Factory":
            self.build_building("factory")
        elif button.text == "Starport":
            self.build_building("starport")
        elif button.text == "Attack +1":
            self.research_upgrade('attack')
        elif button.text == "Armor +1":
            self.research_upgrade('armor')
        elif button.text == "Stim Pack":
            self.research_upgrade('stim')
        elif button.text == "Pause":
            self.toggle_pause()
        elif button.text.startswith("Speed:"):
            self.change_speed()
        elif button.text == "Sound":
            self.toggle_sound()
    
    def build_unit(self, unit_type):
        costs = {
            "worker": {'minerals': 50, 'gas': 0, 'supply': 1},
            "marine": {'minerals': 100, 'gas': 0, 'supply': 1},
            "tank": {'minerals': 150, 'gas': 50, 'supply': 2},
            "medic": {'minerals': 75, 'gas': 25, 'supply': 1},
            "wraith": {'minerals': 200, 'gas': 100, 'supply': 2}
        }
        
        cost = costs[unit_type]
        
        # Check building requirements
        if unit_type == "marine" or unit_type == "medic":
            if not self.barracks or not self.barracks.is_complete():
                print("Build a Barracks first!")
                return
        elif unit_type == "tank":
            if not self.factory or not self.factory.is_complete():
                print("Build a Factory first!")
                return
        elif unit_type == "wraith":
            if not self.starport or not self.starport.is_complete():
                print("Build a Starport first!")
                return
        
        if (self.minerals >= cost['minerals'] and self.gas >= cost['gas'] and 
            self.supply + cost['supply'] <= self.max_supply):
            self.minerals -= cost['minerals']
            self.gas -= cost['gas']
            self.supply += cost['supply']
            
            x = self.player_base_x + 150 + random.uniform(0, 100)
            y = self.player_base_y + random.uniform(-100, 100)
            
            self.units.append(Unit(x, y, unit_type, self))
            print(f"Built {unit_type}")
    
    def build_building(self, building_type):
        costs = {
            "barracks": {'minerals': 150, 'gas': 0},
            "factory": {'minerals': 200, 'gas': 100},
            "starport": {'minerals': 300, 'gas': 200}
        }
        
        cost = costs[building_type]
        
        if self.minerals >= cost['minerals'] and self.gas >= cost['gas']:
            self.minerals -= cost['minerals']
            self.gas -= cost['gas']
            
            x = self.player_base_x + 200 + random.uniform(0, 100)
            y = self.player_base_y + random.uniform(-75, 75)
            
            building = Building(x, y, building_type)
            self.buildings.append(building)
            
            # Store reference
            if building_type == "barracks":
                self.barracks = building
            elif building_type == "factory":
                self.factory = building
            elif building_type == "starport":
                self.starport = building
            
            print(f"Building {building_type}...")
    
    def research_upgrade(self, upgrade_type):
        costs = {
            'attack': {'minerals': 200, 'gas': 100},
            'armor': {'minerals': 150, 'gas': 75},
            'stim': {'minerals': 100, 'gas': 100}
        }
        
        cost = costs[upgrade_type]
        
        if self.minerals >= cost['minerals'] and self.gas >= cost['gas']:
            self.minerals -= cost['minerals']
            self.gas -= cost['gas']
            
            if upgrade_type == 'stim':
                self.research['stim'] = True
                # Apply stim to all marines
                for unit in self.units:
                    if unit.type == "marine":
                        unit.has_stim = True
                        unit.speed *= 1.5
                        unit.attack_speed = int(unit.attack_speed * 0.7)
                print("Stim Pack researched! Marines move and attack faster!")
            else:
                self.research[upgrade_type] += 1
                # Apply upgrades to all units
                for unit in self.units:
                    if unit.type in ["marine", "tank", "wraith"]:
                        if upgrade_type == 'attack':
                            unit.damage = int(unit.damage * 1.25)
                        elif upgrade_type == 'armor':
                            unit.max_health = int(unit.max_health * 1.2)
                            unit.health = int(unit.health * 1.2)
                print(f"{upgrade_type.capitalize()} upgraded to level {self.research[upgrade_type]}!")
    
    def toggle_pause(self):
        self.paused = not self.paused
        self.pause_button.text = "Resume" if self.paused else "Pause"
    
    def change_speed(self):
        self.game_speed = self.game_speed + 0.5 if self.game_speed < 3.0 else 0.5
        self.speed_button.text = f"Speed: {self.game_speed}x"
    
    def toggle_sound(self):
        self.sound_button.text = "Muted" if self.sound_button.text == "Sound" else "Sound"