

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
	elements: []
};

const SCROLL_SPEED = 1;


// MOVEMENT:

function onPress(key) {

};

function stepRender() {
	if (state.yVel === 0) return;
	
	const vel = state.yVel * SCROLL_SPEED;

	for (const elem of state.elements) {
		elem.step(vel);
	};
};


const renderer = setInterval(stepRender, 1);


document.addEventListener("keydown")