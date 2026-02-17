// Mini StarCraft - Enhanced RTS Game
class Game {
    constructor() {
        this.canvas = document.getElementById('gameCanvas');
        this.ctx = this.canvas.getContext('2d');
        
        // Game state
        this.minerals = 200;
        this.gas = 100;
        this.supply = 3;
        this.maxSupply = 30;
        this.selectedUnits = [];
        this.selectionBox = null;
        this.gameTime = 0;
        this.waveNumber = 0;
        this.gameOver = false;
        this.victory = false;
        this.paused = false;
        this.gameSpeed = 1.0;
        
        // Camera
        this.camera = {
            x: 0,
            y: 0,
            width: this.canvas.width,
            height: this.canvas.height
        };
        
        // World bounds (match canvas for now)
        this.worldWidth = this.canvas.width;
        this.worldHeight = this.canvas.height;
        
        // Units
        this.units = [];
        this.enemyUnits = [];
        this.buildings = [];
        this.resources = [];
        this.particles = [];
        this.projectiles = [];
        
        // Player buildings
        this.playerBase = {
            x: 150,
            y: 300,
            width: 100,
            height: 80,
            health: 1500,
            maxHealth: 1500,
            color: '#00cc66',
            type: 'base'
        };
        
        this.barracks = null;
        this.factory = null;
        this.starport = null;
        
        // Enemy base
        this.enemyBase = {
            x: 650,
            y: 300,
            width: 100,
            height: 80,
            health: 2000,
            maxHealth: 2000,
            color: '#cc0000',
            type: 'enemy_base'
        };
        
        // Research
        this.research = {
            attack: 0,
            armor: 0,
            stim: false
        };
        
        // Initialize game
        this.initResources();
        this.initBuildings();
        this.spawnInitialUnits();
        
        // Setup controls
        this.setupControls();
        
        // Start game loop
        this.lastTime = 0;
        this.gameLoop(0);
        
        // Start enemy waves
        this.startEnemyWaves();
        
        // Update UI
        this.updateUI();
    }
    
    initResources() {
        // Create mineral patches
        for (let i = 0; i < 4; i++) {
            this.resources.push({
                x: 200 + i * 150,
                y: 100 + Math.random() * 200,
                type: 'mineral',
                amount: 1500,
                color: '#66ccff',
                radius: 25
            });
        }
        
        // Create gas geysers
        for (let i = 0; i < 2; i++) {
            this.resources.push({
                x: 250 + i * 300,
                y: 500,
                type: 'gas',
                amount: 750,
                color: '#00cc66',
                radius: 25
            });
        }
    }
    
    initBuildings() {
        this.buildings.push(this.playerBase);
        this.buildings.push(this.enemyBase);
    }
    
    spawnInitialUnits() {
        // Spawn initial workers
        for (let i = 0; i < 4; i++) {
            this.units.push(new Worker(
                200 + i * 40,
                350 + i * 20,
                this
            ));
        }
        
        // Spawn initial marines for defense
        for (let i = 0; i < 3; i++) {
            this.units.push(new Marine(
                250 + i * 60,
                280,
                this
            ));
        }
        
        // Initial enemy units
        for (let i = 0; i < 2; i++) {
            this.enemyUnits.push(new EnemyMarine(
                550 + i * 80,
                280 + i * 40,
                this
            ));
        }
    }
    
    setupControls() {
        // Mouse controls
        this.canvas.addEventListener('mousedown', (e) => this.onMouseDown(e));
        this.canvas.addEventListener('mousemove', (e) => this.onMouseMove(e));
        this.canvas.addEventListener('mouseup', (e) => this.onMouseUp(e));
        this.canvas.addEventListener('contextmenu', (e) => e.preventDefault());
        
        // Button controls
        document.getElementById('buildWorker').addEventListener('click', () => this.buildUnit('worker'));
        document.getElementById('buildMarine').addEventListener('click', () => this.buildUnit('marine'));
        document.getElementById('buildTank').addEventListener('click', () => this.buildUnit('tank'));
        document.getElementById('buildMedic').addEventListener('click', () => this.buildUnit('medic'));
        document.getElementById('buildWraith').addEventListener('click', () => this.buildUnit('wraith'));
        
        document.getElementById('buildBarracks').addEventListener('click', () => this.buildBuilding('barracks'));
        document.getElementById('buildFactory').addEventListener('click', () => this.buildBuilding('factory'));
        document.getElementById('buildStarport').addEventListener('click', () => this.buildBuilding('starport'));
        
        document.getElementById('upgradeAttack').addEventListener('click', () => this.researchUpgrade('attack'));
        document.getElementById('upgradeArmor').addEventListener('click', () => this.researchUpgrade('armor'));
        document.getElementById('researchStim').addEventListener('click', () => this.researchUpgrade('stim'));
        
        document.getElementById('pauseBtn').addEventListener('click', () => this.togglePause());
        document.getElementById('speedBtn').addEventListener('click', () => this.changeSpeed());
        document.getElementById('soundBtn').addEventListener('click', () => this.toggleSound());
        
        // Keyboard controls
        document.addEventListener('keydown', (e) => this.onKeyDown(e));
        
        // Camera edge scrolling (disabled for now)
        // this.canvas.addEventListener('mousemove', (e) => this.handleEdgeScroll(e));
    }
    
    screenToWorld(screenX, screenY) {
        const rect = this.canvas.getBoundingClientRect();
        // Get mouse position relative to canvas, considering CSS scaling
        const x = (screenX - rect.left) * (this.canvas.width / rect.width);
        const y = (screenY - rect.top) * (this.canvas.height / rect.height);
        return { x, y };
    }
    
    worldToScreen(worldX, worldY) {
        return {
            x: worldX,
            y: worldY
        };
    }
    
    onMouseDown(e) {
        const pos = this.screenToWorld(e.clientX, e.clientY);
        
        if (e.button === 0) { // Left click
            this.selectionBox = { startX: pos.x, startY: pos.y, endX: pos.x, endY: pos.y };
        }
    }
    
    onMouseMove(e) {
        if (this.selectionBox) {
            const pos = this.screenToWorld(e.clientX, e.clientY);
            this.selectionBox.endX = pos.x;
            this.selectionBox.endY = pos.y;
        }
    }
    
    onMouseUp(e) {
        const pos = this.screenToWorld(e.clientX, e.clientY);
        
        if (e.button === 0) { // Left click - selection
            if (this.selectionBox) {
                // Select units in box
                this.selectedUnits = [];
                const left = Math.min(this.selectionBox.startX, this.selectionBox.endX);
                const right = Math.max(this.selectionBox.startX, this.selectionBox.endX);
                const top = Math.min(this.selectionBox.startY, this.selectionBox.endY);
                const bottom = Math.max(this.selectionBox.startY, this.selectionBox.endY);
                
                this.units.forEach(unit => {
                    if (unit.x >= left && unit.x <= right && 
                        unit.y >= top && unit.y <= bottom) {
                        this.selectedUnits.push(unit);
                        unit.selected = true;
                    } else {
                        unit.selected = false;
                    }
                });
                
                this.selectionBox = null;
            } else {
                // Single click selection
                this.selectedUnits.forEach(u => u.selected = false);
                this.selectedUnits = [];
                
                // Check if clicked on a unit
                for (let i = this.units.length - 1; i >= 0; i--) {
                    const unit = this.units[i];
                    const dx = pos.x - unit.x;
                    const dy = pos.y - unit.y;
                    const distance = Math.sqrt(dx * dx + dy * dy);
                    
                    if (distance <= unit.radius) {
                        unit.selected = true;
                        this.selectedUnits.push(unit);
                        break;
                    }
                }
            }
        } else if (e.button === 2) { // Right click - command
            if (this.selectedUnits.length > 0) {
                // Check if clicking on enemy
                let target = null;
                for (const enemy of this.enemyUnits) {
                    const dx = pos.x - enemy.x;
                    const dy = pos.y - enemy.y;
                    if (Math.sqrt(dx * dx + dy * dy) <= enemy.radius) {
                        target = enemy;
                        break;
                    }
                }
                
                // Check if clicking on enemy base
                if (!target) {
                    const dx = pos.x - this.enemyBase.x;
                    const dy = pos.y - this.enemyBase.y;
                    if (Math.abs(dx) <= this.enemyBase.width/2 && Math.abs(dy) <= this.enemyBase.height/2) {
                        target = this.enemyBase;
                    }
                }
                
                // Check if clicking on resource
                if (!target) {
                    for (const resource of this.resources) {
                        const dx = pos.x - resource.x;
                        const dy = pos.y - resource.y;
                        if (Math.sqrt(dx * dx + dy * dy) <= resource.radius) {
                            target = resource;
                            break;
                        }
                    }
                }
                
                // Issue command
                this.selectedUnits.forEach(unit => {
                    if (target) {
                        if (target === this.enemyBase || target.type === 'enemy') {
                            unit.attack(target);
                        } else if (target.type === 'mineral' || target.type === 'gas') {
                            unit.gather(target);
                        }
                    } else {
                        unit.moveTo(pos.x, pos.y);
                        
                        // Create move indicator particles
                        for (let i = 0; i < 3; i++) {
                            this.particles.push({
                                x: pos.x + Math.random() * 20 - 10,
                                y: pos.y + Math.random() * 20 - 10,
                                vx: Math.random() * 4 - 2,
                                vy: Math.random() * 4 - 2,
                                life: 1.0,
                                color: '#00ccff',
                                size: 3
                            });
                        }
                    }
                });
            }
        }
    }
    
    handleEdgeScroll(e) {
        const edgeThreshold = 50;
        const scrollSpeed = 15;
        const rect = this.canvas.getBoundingClientRect();
        const x = e.clientX - rect.left;
        const y = e.clientY - rect.top;
        
        if (x < edgeThreshold) {
            this.camera.x = Math.max(0, this.camera.x - scrollSpeed);
        }
        if (x > this.canvas.width - edgeThreshold) {
            this.camera.x = Math.min(this.worldWidth - this.camera.width, this.camera.x + scrollSpeed);
        }
        if (y < edgeThreshold) {
            this.camera.y = Math.max(0, this.camera.y - scrollSpeed);
        }
        if (y > this.canvas.height - edgeThreshold) {
            this.camera.y = Math.min(this.worldHeight - this.camera.height, this.camera.y + scrollSpeed);
        }
    }
    
    onKeyDown(e) {
        // Number keys for unit selection
        if (e.key >= '1' && e.key <= '5') {
            const types = ['worker', 'marine', 'tank', 'medic', 'wraith'];
            const type = types[parseInt(e.key) - 1];
            this.selectedUnits.forEach(u => u.selected = false);
            this.selectedUnits = this.units.filter(u => u.constructor.name.toLowerCase() === type);
            this.selectedUnits.forEach(u => u.selected = true);
        }
        
        // Camera controls (disabled for now)
        const cameraSpeed = 20;
        switch(e.key) {
            case ' ':
                // Space bar does nothing for now
                break;
            case 'p':
            case 'P':
                this.togglePause();
                break;
            case '+':
            case '=':
                this.gameSpeed = Math.min(3.0, this.gameSpeed + 0.5);
                this.updateSpeedButton();
                break;
            case '-':
            case '_':
                this.gameSpeed = Math.max(0.5, this.gameSpeed - 0.5);
                this.updateSpeedButton();
                break;
        }
    }
    
    buildUnit(type) {
        const costs = {
            worker: { minerals: 50, gas: 0, supply: 1 },
            marine: { minerals: 100, gas: 0, supply: 1 },
            tank: { minerals: 150, gas: 50, supply: 2 },
            medic: { minerals: 75, gas: 25, supply: 1 },
            wraith: { minerals: 200, gas: 100, supply: 2 }
        };
        
        const cost = costs[type];
        
        // Check building requirements
        if (type === 'marine' || type === 'medic') {
            if (!this.barracks) {
                alert('Build a Barracks first!');
                return;
            }
        } else if (type === 'tank') {
            if (!this.factory) {
                alert('Build a Factory first!');
                return;
            }
        } else if (type === 'wraith') {
            if (!this.starport) {
                alert('Build a Starport first!');
                return;
            }
        }
        
        if (this.minerals >= cost.minerals && this.gas >= cost.gas && 
            this.supply + cost.supply <= this.maxSupply) {
            this.minerals -= cost.minerals;
            this.gas -= cost.gas;
            this.supply += cost.supply;
            
            const x = this.playerBase.x + 100 + Math.random() * 50;
            const y = this.playerBase.y + Math.random() * 100 - 50;
            
            let unit;
            switch(type) {
                case 'worker':
                    unit = new Worker(x, y, this);
                    break;
                case 'marine':
                    unit = new Marine(x, y, this);
                    break;
                case 'tank':
                    unit = new Tank(x, y, this);
                    break;
                case 'medic':
                    unit = new Medic(x, y, this);
                    break;
                case 'wraith':
                    unit = new Wraith(x, y, this);
                    break;
            }
            
            this.units.push(unit);
            this.updateUI();
            
            // Create build particles
            for (let i = 0; i < 10; i++) {
                this.particles.push({
                    x: x + Math.random() * 40 - 20,
                    y: y + Math.random() * 40 - 20,
                    vx: Math.random() * 6 - 3,
                    vy: Math.random() * 6 - 3,
                    life: 1.0,
                    color: '#ffcc00',
                    size: 4
                });
            }
        }
    }
    
    buildBuilding(type) {
        const costs = {
            barracks: { minerals: 150, gas: 0 },
            factory: { minerals: 200, gas: 100 },
            starport: { minerals: 300, gas: 200 }
        };
        
        const cost = costs[type];
        
        if (this.minerals >= cost.minerals && this.gas >= cost.gas) {
            this.minerals -= cost.minerals;
            this.gas -= cost.gas;
            
            const x = this.playerBase.x + 150 + Math.random() * 50;
            const y = this.playerBase.y + Math.random() * 100 - 50;
            
            const building = {
                x: x,
                y: y,
                width: 80,
                height: 60,
                health: 500,
                maxHealth: 500,
                color: type === 'barracks' ? '#996633' : type === 'factory' ? '#666666' : '#336699',
                type: type,
                buildTime: 0,
                maxBuildTime: 5000 // 5 seconds
            };
            
            this.buildings.push(building);
            
            // Store reference
            if (type === 'barracks') this.barracks = building;
            else if (type === 'factory') this.factory = building;
            else if (type === 'starport') this.starport = building;
            
            this.updateUI();
        }
    }
    
    researchUpgrade(type) {
        const costs = {
            attack: { minerals: 200, gas: 100 },
            armor: { minerals: 150, gas: 75 },
            stim: { minerals: 100, gas: 100 }
        };
        
        const cost = costs[type];
        
        if (this.minerals >= cost.minerals && this.gas >= cost.gas) {
            this.minerals -= cost.minerals;
            this.gas -= cost.gas;
            
            if (type === 'stim') {
                this.research.stim = true;
                // Apply stim to all marines
                this.units.forEach(unit => {
                    if (unit instanceof Marine) {
                        unit.hasStim = true;
                        unit.speed *= 1.5;
                        unit.attackSpeed *= 0.7;
                    }
                });
                alert('Stim Pack researched! Marines move and attack faster!');
            } else {
                this.research[type]++;
                // Apply upgrades to all units
                this.units.forEach(unit => {
                    if (unit instanceof Marine || unit instanceof Tank || unit instanceof Wraith) {
                        if (type === 'attack') {
                            unit.damage *= 1.25;
                        } else if (type === 'armor') {
                            unit.maxHealth *= 1.2;
                            unit.health *= 1.2;
                        }
                    }
                });
                alert(`${type.charAt(0).toUpperCase() + type.slice(1)} upgraded to level ${this.research[type]}!`);
            }
            
            this.updateUI();
        }
    }
    
    togglePause() {
        this.paused = !this.paused;
        document.getElementById('pauseBtn').textContent = this.paused ? '▶️ Resume' : '⏸️ Pause';
    }
    
    changeSpeed() {
        this.gameSpeed = this.gameSpeed >= 3.0 ? 0.5 : this.gameSpeed + 0.5;
        this.updateSpeedButton();
    }
    
    updateSpeedButton() {
        document.getElementById('speedBtn').textContent = `▶️ Speed: ${this.gameSpeed}x`;
    }
    
    toggleSound() {
        // Sound toggle implementation
        const btn = document.getElementById('soundBtn');
        btn.textContent = btn.textContent === '🔊 Sound' ? '🔇 Muted' : '🔊 Sound';
    }
    
    startEnemyWaves() {
        setInterval(() => {
            if (!this.gameOver && !this.paused) {
                this.waveNumber++;
                this.spawnEnemyWave();
            }
        }, 45000 / this.gameSpeed); // Adjust wave timing based on game speed
    }
    
    spawnEnemyWave() {
        const waveSize = 4 + this.waveNumber * 2;
        
        for (let i = 0; i < waveSize; i++) {
            const angle = Math.random() * Math.PI * 2;
            const distance = 100 + Math.random() * 50;
            const x = this.enemyBase.x + Math.cos(angle) * distance;
            const y = this.enemyBase.y + Math.sin(angle) * distance;
            
            // Spawn different enemy types based on wave number
            let enemy;
            const rand = Math.random();
            
            if (this.waveNumber >= 5 && rand < 0.2) {
                enemy = new EnemyWraith(x, y, this);
            } else if (this.waveNumber >= 3 && rand < 0.4) {
                enemy = new EnemyTank(x, y, this);
            } else if (this.waveNumber >= 2 && rand < 0.7) {
                enemy = new EnemyMarine(x, y, this);
            } else {
                enemy = new EnemyWorker(x, y, this);
            }
            
            // Set target to player base with some variation
            const targetX = this.playerBase.x + Math.random() * 200 - 100;
            const targetY = this.playerBase.y + Math.random() * 200 - 100;
            enemy.moveTo(targetX, targetY);
            this.enemyUnits.push(enemy);
        }
        
        console.log(`Wave ${this.waveNumber} incoming! ${waveSize} enemies`);
    }
    
    updateUI() {
        document.getElementById('minerals').textContent = Math.floor(this.minerals);
        document.getElementById('gas').textContent = Math.floor(this.gas);
        document.getElementById('supply').textContent = `${this.supply}/${this.maxSupply}`;
        
        // Update button states
        const unitCosts = {
            buildWorker: { minerals: 50, gas: 0, supply: 1 },
            buildMarine: { minerals: 100, gas: 0, supply: 1 },
            buildTank: { minerals: 150, gas: 50, supply: 2 },
            buildMedic: { minerals: 75, gas: 25, supply: 1 },
            buildWraith: { minerals: 200, gas: 100, supply: 2 }
        };
        
        const buildingCosts = {
            buildBarracks: { minerals: 150, gas: 0 },
            buildFactory: { minerals: 200, gas: 100 },
            buildStarport: { minerals: 300, gas: 200 }
        };
        
        const upgradeCosts = {
            upgradeAttack: { minerals: 200, gas: 100 },
            upgradeArmor: { minerals: 150, gas: 75 },
            researchStim: { minerals: 100, gas: 100 }
        };
        
        // Update unit buttons
        for (const [id, cost] of Object.entries(unitCosts)) {
            const button = document.getElementById(id);
            const canAfford = this.minerals >= cost.minerals && this.gas >= cost.gas && 
                             this.supply + cost.supply <= this.maxSupply;
            button.disabled = !canAfford;
            
            // Add building requirement indicators
            if (id === 'buildMarine' || id === 'buildMedic') {
                button.title = `Cost: ${cost.minerals} Minerals${cost.gas > 0 ? `, ${cost.gas} Gas` : ''}\nRequires: Barracks`;
                button.disabled = button.disabled || !this.barracks;
            } else if (id === 'buildTank') {
                button.title = `Cost: ${cost.minerals} Minerals${cost.gas > 0 ? `, ${cost.gas} Gas` : ''}\nRequires: Factory`;
                button.disabled = button.disabled || !this.factory;
            } else if (id === 'buildWraith') {
                button.title = `Cost: ${cost.minerals} Minerals${cost.gas > 0 ? `, ${cost.gas} Gas` : ''}\nRequires: Starport`;
                button.disabled = button.disabled || !this.starport;
            } else {
                button.title = `Cost: ${cost.minerals} Minerals${cost.gas > 0 ? `, ${cost.gas} Gas` : ''}`;
            }
        }
        
        // Update building buttons
        for (const [id, cost] of Object.entries(buildingCosts)) {
            const button = document.getElementById(id);
            button.disabled = this.minerals < cost.minerals || this.gas < cost.gas;
            button.title = `Cost: ${cost.minerals} Minerals${cost.gas > 0 ? `, ${cost.gas} Gas` : ''}`;
        }
        
        // Update upgrade buttons
        for (const [id, cost] of Object.entries(upgradeCosts)) {
            const button = document.getElementById(id);
            button.disabled = this.minerals < cost.minerals || this.gas < cost.gas;
            
            if (id === 'researchStim' && this.research.stim) {
                button.disabled = true;
                button.textContent = '💉 Researched';
            }
            
            button.title = `Cost: ${cost.minerals} Minerals${cost.gas > 0 ? `, ${cost.gas} Gas` : ''}`;
        }
    }
    
    gameLoop(timestamp) {
        const deltaTime = timestamp - this.lastTime;
        this.lastTime = timestamp;
        
        if (!this.gameOver && !this.paused) {
            const scaledDelta = deltaTime * this.gameSpeed;
            this.gameTime += scaledDelta / 1000;
            
            // Update buildings under construction
            this.buildings.forEach(building => {
                if (building.buildTime !== undefined && building.buildTime < building.maxBuildTime) {
                    building.buildTime = Math.min(building.maxBuildTime, building.buildTime + scaledDelta);
                    if (building.buildTime >= building.maxBuildTime) {
                        // Building complete
                        this.createParticles(building.x, building.y, '#00ff00', 20);
                    }
                }
            });
            
            // Update all units
            this.units.forEach(unit => unit.update(scaledDelta));
            this.enemyUnits.forEach(unit => unit.update(scaledDelta));
            
            // Update projectiles
            this.projectiles.forEach((proj, index) => {
                proj.x += proj.vx * (scaledDelta / 16);
                proj.y += proj.vy * (scaledDelta / 16);
                proj.life -= scaledDelta / 1000;
                
                if (proj.life <= 0) {
                    this.projectiles.splice(index, 1);
                }
            });
            
            // Update particles
            this.particles.forEach((particle, index) => {
                particle.x += particle.vx * (scaledDelta / 16);
                particle.y += particle.vy * (scaledDelta / 16);
                particle.life -= scaledDelta / 1000;
                
                if (particle.life <= 0) {
                    this.particles.splice(index, 1);
                }
            });
            
            // Check for collisions and combat
            this.checkCombat();
            
            // Check win/lose conditions
            this.checkGameState();
        }
        
        // Draw everything
        this.draw();
        
        // Continue game loop
        requestAnimationFrame((t) => this.gameLoop(t));
    }
    
    createParticles(x, y, color, count) {
        for (let i = 0; i < count; i++) {
            this.particles.push({
                x: x + Math.random() * 40 - 20,
                y: y + Math.random() * 40 - 20,
                vx: Math.random() * 8 - 4,
                vy: Math.random() * 8 - 4,
                life: 1.0,
                color: color,
                size: Math.random() * 3 + 2
            });
        }
    }
    
    createProjectile(fromX, fromY, toX, toY, color, speed = 10) {
        const dx = toX - fromX;
        const dy = toY - fromY;
        const distance = Math.sqrt(dx * dx + dy * dy);
        
        this.projectiles.push({
            x: fromX,
            y: fromY,
            vx: (dx / distance) * speed,
            vy: (dy / distance) * speed,
            life: 2.0,
            color: color,
            size: 3
        });
    }
    
    checkCombat() {
        // Player units vs enemy units
        for (const unit of this.units) {
            if (unit.health <= 0) continue;
            
            // Find enemies in range
            for (const enemy of this.enemyUnits) {
                if (enemy.health <= 0) continue;
                
                const dx = unit.x - enemy.x;
                const dy = unit.y - enemy.y;
                const distance = Math.sqrt(dx * dx + dy * dy);
                
                if (distance < unit.range + enemy.radius) {
                    if (!unit.target || unit.target.health <= 0) {
                        unit.attack(enemy);
                    }
                    
                    // Auto-attack if in range
                    if (unit.cooldown <= 0) {
                        // Create projectile for ranged attacks
                        if (unit.range > 30) {
                            this.createProjectile(unit.x, unit.y, enemy.x, enemy.y, '#ff0000');
                        }
                        
                        enemy.takeDamage(unit.damage);
                        unit.cooldown = unit.attackSpeed;
                        
                        if (enemy.health <= 0) {
                            // Reward for killing enemy
                            this.minerals += 30;
                            this.gas += 15;
                            this.createParticles(enemy.x, enemy.y, '#ff0000', 15);
                            this.updateUI();
                        }
                    }
                }
            }
            
            // Attack enemy base
            const dx = unit.x - this.enemyBase.x;
            const dy = unit.y - this.enemyBase.y;
            if (Math.abs(dx) < unit.range + 50 && Math.abs(dy) < unit.range + 40) {
                if (unit.cooldown <= 0) {
                    this.enemyBase.health -= unit.damage;
                    unit.cooldown = unit.attackSpeed;
                    this.createParticles(this.enemyBase.x, this.enemyBase.y, '#ff0000', 5);
                    
                    if (this.enemyBase.health <= 0) {
                        this.createParticles(this.enemyBase.x, this.enemyBase.y, '#ff0000', 50);
                    }
                }
            }
        }
        
        // Enemy units vs player units and base
        for (const enemy of this.enemyUnits) {
            if (enemy.health <= 0) continue;
            
            // Find closest player unit
            let closestUnit = null;
            let closestDistance = Infinity;
            
            for (const unit of this.units) {
                if (unit.health <= 0) continue;
                
                const dx = enemy.x - unit.x;
                const dy = enemy.y - unit.y;
                const distance = Math.sqrt(dx * dx + dy * dy);
                
                if (distance < closestDistance) {
                    closestDistance = distance;
                    closestUnit = unit;
                }
            }
            
            // Attack if in range
            if (closestUnit && closestDistance < enemy.range + closestUnit.radius) {
                if (enemy.cooldown <= 0) {
                    // Create projectile for ranged attacks
                    if (enemy.range > 30) {
                        this.createProjectile(enemy.x, enemy.y, closestUnit.x, closestUnit.y, '#cc0000');
                    }
                    
                    closestUnit.takeDamage(enemy.damage);
                    enemy.cooldown = enemy.attackSpeed;
                    
                    if (closestUnit.health <= 0) {
                        this.createParticles(closestUnit.x, closestUnit.y, '#cc0000', 10);
                    }
                }
            } else {
                // Move toward player base
                const dx = this.playerBase.x - enemy.x;
                const dy = this.playerBase.y - enemy.y;
                const distance = Math.sqrt(dx * dx + dy * dy);
                
                if (distance < enemy.range + 50) {
                    if (enemy.cooldown <= 0) {
                        this.playerBase.health -= enemy.damage;
                        enemy.cooldown = enemy.attackSpeed;
                        this.createParticles(this.playerBase.x, this.playerBase.y, '#cc0000', 5);
                    }
                }
            }
        }
        
        // Clean up dead units
        this.units = this.units.filter(unit => unit.health > 0);
        this.enemyUnits = this.enemyUnits.filter(unit => unit.health > 0);
        this.selectedUnits = this.selectedUnits.filter(unit => unit.health > 0);
    }
    
    checkGameState() {
        if (this.playerBase.health <= 0) {
            this.gameOver = true;
            alert('Game Over! Your base was destroyed!');
        } else if (this.enemyBase.health <= 0) {
            this.gameOver = true;
            this.victory = true;
            alert('Victory! You destroyed the enemy base!');
        }
    }
    
    draw() {
        const ctx = this.ctx;
        
        // Clear canvas
        ctx.fillStyle = '#0a0a1a';
        ctx.fillRect(0, 0, this.canvas.width, this.canvas.height);
        
        // Save context
        ctx.save();
        
        // Draw grid
        ctx.strokeStyle = 'rgba(255, 255, 255, 0.1)';
        ctx.lineWidth = 1;
        for (let x = 0; x < this.worldWidth; x += 50) {
            ctx.beginPath();
            ctx.moveTo(x, 0);
            ctx.lineTo(x, this.worldHeight);
            ctx.stroke();
        }
        for (let y = 0; y < this.worldHeight; y += 50) {
            ctx.beginPath();
            ctx.moveTo(0, y);
            ctx.lineTo(this.worldWidth, y);
            ctx.stroke();
        }
        
        // Draw resources
        this.resources.forEach(resource => {
            ctx.fillStyle = resource.color;
            ctx.beginPath();
            ctx.arc(resource.x, resource.y, resource.radius, 0, Math.PI * 2);
            ctx.fill();
            
            // Resource icon
            ctx.fillStyle = '#fff';
            ctx.font = '16px Arial';
            ctx.textAlign = 'center';
            ctx.textBaseline = 'middle';
            ctx.fillText(resource.type === 'mineral' ? '⛏️' : '💨', resource.x, resource.y);
            
            // Resource amount
            ctx.font = '10px Arial';
            ctx.fillText(`${resource.amount}`, resource.x, resource.y + 20);
        });
        
        // Draw buildings
        this.buildings.forEach(building => {
            // Building under construction indicator
            if (building.buildTime !== undefined && building.buildTime < building.maxBuildTime) {
                const progress = building.buildTime / building.maxBuildTime;
                ctx.fillStyle = 'rgba(255, 255, 255, 0.3)';
                ctx.fillRect(
                    building.x - building.width/2,
                    building.y - building.height/2,
                    building.width * progress,
                    building.height
                );
            }
            
            // Building
            ctx.fillStyle = building.color;
            ctx.fillRect(
                building.x - building.width/2,
                building.y - building.height/2,
                building.width,
                building.height
            );
            
            // Health bar
            const healthPercent = building.health / building.maxHealth;
            ctx.fillStyle = '#333';
            ctx.fillRect(
                building.x - building.width/2,
                building.y - building.height/2 - 10,
                building.width,
                5
            );
            ctx.fillStyle = healthPercent > 0.5 ? '#00cc00' : healthPercent > 0.25 ? '#ffcc00' : '#cc0000';
            ctx.fillRect(
                building.x - building.width/2,
                building.y - building.height/2 - 10,
                building.width * healthPercent,
                5
            );
            
            // Building label
            ctx.fillStyle = '#fff';
            ctx.font = '12px Arial';
            ctx.textAlign = 'center';
            let label = '';
            if (building === this.playerBase) label = 'Player Base';
            else if (building === this.enemyBase) label = 'Enemy Base';
            else if (building.type === 'barracks') label = 'Barracks';
            else if (building.type === 'factory') label = 'Factory';
            else if (building.type === 'starport') label = 'Starport';
            ctx.fillText(label, building.x, building.y + building.height/2 + 15);
        });
        
        // Draw projectiles
        this.projectiles.forEach(proj => {
            ctx.fillStyle = proj.color;
            ctx.beginPath();
            ctx.arc(proj.x, proj.y, proj.size, 0, Math.PI * 2);
            ctx.fill();
        });
        
        // Draw particles
        this.particles.forEach(particle => {
            ctx.globalAlpha = particle.life;
            ctx.fillStyle = particle.color;
            ctx.beginPath();
            ctx.arc(particle.x, particle.y, particle.size, 0, Math.PI * 2);
            ctx.fill();
        });
        ctx.globalAlpha = 1.0;
        
        // Draw units
        this.units.forEach(unit => unit.draw(ctx));
        this.enemyUnits.forEach(unit => unit.draw(ctx));
        
        // Draw selection box
        if (this.selectionBox) {
            ctx.strokeStyle = '#00ccff';
            ctx.lineWidth = 2;
            ctx.setLineDash([5, 5]);
            ctx.strokeRect(
                this.selectionBox.startX,
                this.selectionBox.startY,
                this.selectionBox.endX - this.selectionBox.startX,
                this.selectionBox.endY - this.selectionBox.startY
            );
            ctx.setLineDash([]);
        }
        
        // Restore context
        ctx.restore();
        
        // Draw game info (always on screen, not affected by camera)
        ctx.fillStyle = '#fff';
        ctx.font = '16px Arial';
        ctx.textAlign = 'left';
        ctx.fillText(`Wave: ${this.waveNumber}`, 10, 25);
        ctx.fillText(`Units: ${this.units.length}`, 10, 50);
        ctx.fillText(`Enemies: ${this.enemyUnits.length}`, 10, 75);
        ctx.fillText(`Speed: ${this.gameSpeed}x`, 10, 100);
        
        if (this.paused) {
            ctx.fillStyle = 'rgba(0, 0, 0, 0.7)';
            ctx.fillRect(this.canvas.width/2 - 100, this.canvas.height/2 - 50, 200, 100);
            
            ctx.fillStyle = '#ffcc00';
            ctx.font = '32px Arial';
            ctx.textAlign = 'center';
            ctx.fillText('PAUSED', this.canvas.width/2, this.canvas.height/2);
        }
        
        if (this.gameOver) {
            ctx.fillStyle = 'rgba(0, 0, 0, 0.8)';
            ctx.fillRect(0, 0, this.canvas.width, this.canvas.height);
            
            ctx.fillStyle = this.victory ? '#ffcc00' : '#cc0000';
            ctx.font = '48px Arial';
            ctx.textAlign = 'center';
            ctx.fillText(
                this.victory ? 'VICTORY!' : 'GAME OVER',
                this.canvas.width/2,
                this.canvas.height/2 - 50
            );
            
            ctx.fillStyle = '#fff';
            ctx.font = '24px Arial';
            ctx.fillText(
                this.victory ? 'You destroyed the enemy base!' : 'Your base was destroyed!',
                this.canvas.width/2,
                this.canvas.height/2 + 20
            );
            
            ctx.font = '20px Arial';
            ctx.fillText(
                'Refresh the page to play again',
                this.canvas.width/2,
                this.canvas.height/2 + 60
            );
        }
        
        // Draw minimap
        this.drawMinimap();
    }
    
    drawMinimap() {
        const ctx = this.minimapCtx;
        const scaleX = this.minimapCanvas.width / this.worldWidth;
        const scaleY = this.minimapCanvas.height / this.worldHeight;
        
        // Clear minimap
        ctx.fillStyle = '#0a0a1a';
        ctx.fillRect(0, 0, this.minimapCanvas.width, this.minimapCanvas.height);
        
        // Draw resources on minimap
        this.resources.forEach(resource => {
            ctx.fillStyle = resource.color;
            ctx.fillRect(
                resource.x * scaleX - 2,
                resource.y * scaleY - 2,
                4, 4
            );
        });
        
        // Draw buildings on minimap
        this.buildings.forEach(building => {
            ctx.fillStyle = building.color;
            ctx.fillRect(
                building.x * scaleX - 3,
                building.y * scaleY - 3,
                6, 6
            );
        });
        
        // Draw player units on minimap
        this.units.forEach(unit => {
            ctx.fillStyle = unit.getColor();
            ctx.fillRect(
                unit.x * scaleX - 1,
                unit.y * scaleY - 1,
                2, 2
            );
        });
        
        // Draw enemy units on minimap
        this.enemyUnits.forEach(unit => {
            ctx.fillStyle = '#cc0000';
            ctx.fillRect(
                unit.x * scaleX - 1,
                unit.y * scaleY - 1,
                2, 2
            );
        });
        
        // Draw viewport indicator on minimap (static for now)
        ctx.strokeStyle = '#00ccff';
        ctx.lineWidth = 1;
        ctx.strokeRect(
            0,
            0,
            this.minimapCanvas.width,
            this.minimapCanvas.height
        );
    }
}

// Base Unit Class
class Unit {
    constructor(x, y, game, type) {
        this.x = x;
        this.y = y;
        this.game = game;
        this.type = type;
        this.health = 100;
        this.maxHealth = 100;
        this.speed = 1;
        this.target = null;
        this.destination = null;
        this.selected = false;
        this.radius = 15;
        this.cooldown = 0;
        this.attackSpeed = 1000; // ms
        this.damage = 10;
        this.range = 50;
        this.resource = null;
        this.carrying = 0;
        this.maxCarry = 10;
    }
    
    update(deltaTime) {
        // Update cooldown
        if (this.cooldown > 0) {
            this.cooldown -= deltaTime;
        }
        
        // Move toward destination
        if (this.destination) {
            const dx = this.destination.x - this.x;
            const dy = this.destination.y - this.y;
            const distance = Math.sqrt(dx * dx + dy * dy);
            
            if (distance > 5) {
                this.x += (dx / distance) * this.speed * (deltaTime / 16);
                this.y += (dy / distance) * this.speed * (deltaTime / 16);
            } else {
                this.destination = null;
                
                // If reached resource, start gathering
                if (this.resource && this.carrying < this.maxCarry) {
                    this.gather(this.resource);
                }
            }
        }
        
        // Auto-return resources when full
        if (this.carrying >= this.maxCarry && this.resource) {
            this.returnResources();
        }
    }
    
    moveTo(x, y) {
        this.destination = { x, y };
        this.target = null;
        this.resource = null;
    }
    
    attack(target) {
        this.target = target;
        this.resource = null;
        this.destination = null;
    }
    
    gather(resource) {
        this.resource = resource;
        this.target = null;
        this.destination = { x: resource.x, y: resource.y };
    }
    
    returnResources() {
        if (this.carrying > 0) {
            // Return to base
            this.destination = { 
                x: this.game.playerBase.x, 
                y: this.game.playerBase.y 
            };
            this.resource = null;
            this.target = null;
        }
    }
    
    takeDamage(amount) {
        this.health -= amount;
        if (this.health <= 0) {
            this.health = 0;
        }
    }
    
    draw(ctx) {
        // Draw unit circle
        ctx.fillStyle = this.getColor();
        ctx.beginPath();
        ctx.arc(this.x, this.y, this.radius, 0, Math.PI * 2);
        ctx.fill();
        
        // Draw selection ring
        if (this.selected) {
            ctx.strokeStyle = '#00ccff';
            ctx.lineWidth = 2;
            ctx.beginPath();
            ctx.arc(this.x, this.y, this.radius + 3, 0, Math.PI * 2);
            ctx.stroke();
        }
        
        // Draw health bar
        const healthPercent = this.health / this.maxHealth;
        ctx.fillStyle = '#333';
        ctx.fillRect(this.x - 15, this.y - 25, 30, 5);
        ctx.fillStyle = healthPercent > 0.5 ? '#00cc00' : healthPercent > 0.25 ? '#ffcc00' : '#cc0000';
        ctx.fillRect(this.x - 15, this.y - 25, 30 * healthPercent, 5);
        
        // Draw unit icon
        ctx.fillStyle = '#fff';
        ctx.font = '14px Arial';
        ctx.textAlign = 'center';
        ctx.textBaseline = 'middle';
        ctx.fillText(this.getIcon(), this.x, this.y);
        
        // Draw resource indicator if carrying
        if (this.carrying > 0) {
            ctx.fillStyle = '#ffcc00';
            ctx.font = '10px Arial';
            ctx.fillText(`${this.carrying}`, this.x, this.y + 20);
        }
    }
    
    getColor() {
        return '#666'; // Default color
    }
    
    getIcon() {
        return '❓'; // Default icon
    }
}

// Player Units
class Worker extends Unit {
    constructor(x, y, game) {
        super(x, y, game, 'worker');
        this.health = 50;
        this.maxHealth = 50;
        this.speed = 1.5;
        this.radius = 12;
        this.gatherSpeed = 500; // ms per resource
        this.lastGather = 0;
    }
    
    update(deltaTime) {
        super.update(deltaTime);
        
        // Gather resources when at resource
        if (this.resource && this.carrying < this.maxCarry) {
            const dx = this.x - this.resource.x;
            const dy = this.y - this.resource.y;
            const distance = Math.sqrt(dx * dx + dy * dy);
            
            if (distance < 25) {
                this.lastGather += deltaTime;
                if (this.lastGather >= this.gatherSpeed) {
                    if (this.resource.amount > 0) {
                        this.carrying++;
                        this.resource.amount--;
                        this.lastGather = 0;
                        
                        if (this.resource.amount <= 0) {
                            this.resource = null;
                            this.returnResources();
                        }
                    }
                }
            }
        }
        
        // Deposit resources at base
        if (this.carrying > 0 && !this.destination && !this.resource) {
            const dx = this.x - this.game.playerBase.x;
            const dy = this.y - this.game.playerBase.y;
            const distance = Math.sqrt(dx * dx + dy * dy);
            
            if (distance < 40) {
                if (this.resource && this.resource.type === 'mineral') {
                    this.game.minerals += this.carrying;
                } else if (this.resource && this.resource.type === 'gas') {
                    this.game.gas += this.carrying;
                }
                this.carrying = 0;
                this.game.updateUI();
                
                // Return to resource if it exists
                if (this.resource && this.resource.amount > 0) {
                    this.gather(this.resource);
                }
            }
        }
    }
    
    getColor() {
        return '#ffcc00';
    }
    
    getIcon() {
        return '👷';
    }
}

class Marine extends Unit {
    constructor(x, y, game) {
        super(x, y, game, 'marine');
        this.health = 100;
        this.maxHealth = 100;
        this.speed = 1.2;
        this.damage = 15;
        this.range = 60;
        this.attackSpeed = 800;
    }
    
    getColor() {
        return '#3366cc';
    }
    
    getIcon() {
        return '🔫';
    }
}

class Tank extends Unit {
    constructor(x, y, game) {
        super(x, y, game, 'tank');
        this.health = 200;
        this.maxHealth = 200;
        this.speed = 0.8;
        this.damage = 30;
        this.range = 80;
        this.attackSpeed = 1500;
        this.radius = 18;
    }
    
    getColor() {
        return '#666666';
    }
    
    getIcon() {
        return '🚜';
    }
}

// Enemy Units
class EnemyWorker extends Unit {
    constructor(x, y, game) {
        super(x, y, game, 'enemy');
        this.health = 40;
        this.maxHealth = 40;
        this.speed = 1.3;
        this.damage = 5;
        this.range = 20;
    }
    
    getColor() {
        return '#cc6666';
    }
    
    getIcon() {
        return '👹';
    }
}

class EnemyMarine extends Unit {
    constructor(x, y, game) {
        super(x, y, game, 'enemy');
        this.health = 80;
        this.maxHealth = 80;
        this.speed = 1.1;
        this.damage = 12;
        this.range = 50;
        this.attackSpeed = 900;
    }
    
    getColor() {
        return '#cc3333';
    }
    
    getIcon() {
        return '💀';
    }
}

class EnemyTank extends Unit {
    constructor(x, y, game) {
        super(x, y, game, 'enemy');
        this.health = 150;
        this.maxHealth = 150;
        this.speed = 0.7;
        this.damage = 25;
        this.range = 70;
        this.attackSpeed = 1600;
        this.radius = 18;
    }
    
    getColor() {
        return '#990000';
    }
    
    getIcon() {
        return '👾';
    }
}

// New Player Units
class Medic extends Unit {
    constructor(x, y, game) {
        super(x, y, game, 'medic');
        this.health = 75;
        this.maxHealth = 75;
        this.speed = 1.3;
        this.damage = 0; // Medics don't attack
        this.range = 40;
        this.attackSpeed = 1000;
        this.healAmount = 10;
        this.healRange = 60;
    }
    
    update(deltaTime) {
        super.update(deltaTime);
        
        // Auto-heal nearby friendly units
        if (this.cooldown <= 0) {
            for (const unit of this.game.units) {
                if (unit === this || unit.health <= 0 || unit.health >= unit.maxHealth) continue;
                
                const dx = this.x - unit.x;
                const dy = this.y - unit.y;
                const distance = Math.sqrt(dx * dx + dy * dy);
                
                if (distance < this.healRange) {
                    unit.health = Math.min(unit.maxHealth, unit.health + this.healAmount);
                    this.cooldown = this.attackSpeed;
                    
                    // Create heal particles
                    for (let i = 0; i < 3; i++) {
                        this.game.particles.push({
                            x: unit.x + Math.random() * 20 - 10,
                            y: unit.y + Math.random() * 20 - 10,
                            vx: Math.random() * 2 - 1,
                            vy: Math.random() * 2 - 1,
                            life: 1.0,
                            color: '#00ff00',
                            size: 3
                        });
                    }
                    break;
                }
            }
        }
    }
    
    getColor() {
        return '#ffffff';
    }
    
    getIcon() {
        return '🏥';
    }
}

class Wraith extends Unit {
    constructor(x, y, game) {
        super(x, y, game, 'wraith');
        this.health = 120;
        this.maxHealth = 120;
        this.speed = 2.0;
        this.damage = 20;
        this.range = 70;
        this.attackSpeed = 1200;
        this.radius = 14;
        this.isAirUnit = true;
    }
    
    getColor() {
        return '#6699cc';
    }
    
    getIcon() {
        return '✈️';
    }
}

class EnemyWraith extends Unit {
    constructor(x, y, game) {
        super(x, y, game, 'enemy');
        this.health = 100;
        this.maxHealth = 100;
        this.speed = 1.8;
        this.damage = 18;
        this.range = 65;
        this.attackSpeed = 1300;
        this.radius = 14;
        this.isAirUnit = true;
    }
    
    getColor() {
        return '#cc3366';
    }
    
    getIcon() {
        return '👻';
    }
}

// Start the game when page loads
window.addEventListener('load', () => {
    new Game();
});