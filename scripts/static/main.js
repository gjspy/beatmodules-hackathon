

class Elem {

	step(xVel, yVel) {
		this.elem.style.left += xVel
		this.elem.style.top += yVel;
	}

	_spawn() {
		this.elem.style.left = this.posX;
		this.elem.style.top = this.posY;
	}

	constructor(elem, posX, posY) {
		this.elem = elem
		this.posX = posX;
		this.posY = posY;
	}
}


const state = {
	yVel: 0,
	xVel: 0,
	yPos: 0,
	yTravelled: 0,
	elements: []
};

const SCROLL_SPEED = 1;

const SPAWN_EVERY = 10;


// MOVEMENT:

function onPress(event) {
	const k = event.key;

	if      (k === "w") state.yVel = 1
	else if (k === "s") state.yVel = -1;
	else if  (k === "d") state.xVel = 1;
	else if  (k === "a") state.xVel = -1;


	console.log(state);
};

function onUnpress(event) {
	const k = event.key;

	if      (k === "w") state.yVel = 0;
	else if (k === "s") state.yVel = 0;
	else if  (k === "d") state.xVel = 0;
	else if  (k === "a") state.xVel = 0;

	console.log(state);
};

const stallImages = ["green_stall", "pink_stall", "red_stall", "blue_stall"]

const leftRoadX = 

function chooseStall() {
	return stallImages[Math.floor(Math.random() * (stallImages.length-1))]
};

function spawnElement() {
	const domElem = document.createElement("img");
	domElem.src = "./assets/" + chooseStall() + ".png"
};

function stepRender() {
	if (state.yVel === 0) return;
	if (state.yPos == 0 && state.yVel < 0) return;
	
	const vel = state.yVel * SCROLL_SPEED;

	for (const elem of state.elements) {
		elem.step(vel);
	};

	state.yPos += vel;

	if (state.yPos > state.yTravelled) {
		state.yTravelled = state.yPos;

		if ((state.yTravelled % SPAWN_EVERY) === 0) {

		};
	};
};


//const renderer = setInterval(stepRender, 1);


document.addEventListener("keydown", onPress);
document.addEventListener("keyup", onUnpress);