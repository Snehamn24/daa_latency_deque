// Helmet Blind Spot Indicator: LEDs + Buzzer + Mute Button



const int trigL = 9, echoL = 10;

const int trigR = 11, echoR = 12;



const int ledL = 3, ledR = 4;

const int buzzer = 5;

const int btn = 2;



const int LIMIT\_CM = 100;



bool muted = false;

bool lastBtn = HIGH;



unsigned long previousBuzzerTime = 0;

bool buzzerState = false;



float readCm(int trig, int echo) {

&#x20; digitalWrite(trig, LOW);

&#x20; delayMicroseconds(2);



&#x20; digitalWrite(trig, HIGH);

&#x20; delayMicroseconds(10);



&#x20; digitalWrite(trig, LOW);



&#x20; long t = pulseIn(echo, HIGH, 30000);



&#x20; if (t == 0) return 999;



&#x20; return t \* 0.0343 / 2;

}



void setup() {

&#x20; Serial.begin(9600);



&#x20; pinMode(trigL, OUTPUT);

&#x20; pinMode(echoL, INPUT);



&#x20; pinMode(trigR, OUTPUT);

&#x20; pinMode(echoR, INPUT);



&#x20; pinMode(ledL, OUTPUT);

&#x20; pinMode(ledR, OUTPUT);



&#x20; pinMode(buzzer, OUTPUT);

&#x20; pinMode(btn, INPUT\_PULLUP);



&#x20; // Startup test: both LEDs ON + buzzer ON

&#x20; digitalWrite(ledL, HIGH);

&#x20; digitalWrite(ledR, HIGH);



&#x20; analogWrite(buzzer, 255);

&#x20; delay(1000);



&#x20; // Turn everything OFF

&#x20; analogWrite(buzzer, 0);

&#x20; digitalWrite(ledL, LOW);

&#x20; digitalWrite(ledR, LOW);

}



void loop() {



&#x20; // Mute button

&#x20; bool b = digitalRead(btn);



&#x20; if (lastBtn == HIGH \&\& b == LOW) {

&#x20;   muted = !muted;

&#x20;   buzzerState = false;

&#x20;   analogWrite(buzzer, 0);

&#x20;   delay(200);

&#x20; }



&#x20; lastBtn = b;



&#x20; // Read both sensors

&#x20; float l = readCm(trigL, echoL);

&#x20; delay(30);

&#x20; float r = readCm(trigR, echoR);



&#x20; // Detect objects within 100 cm

&#x20; bool leftOn = (l > 0 \&\& l < LIMIT\_CM);

&#x20; bool rightOn = (r > 0 \&\& r < LIMIT\_CM);



&#x20; // LEDs

&#x20; digitalWrite(ledL, leftOn);

&#x20; digitalWrite(ledR, rightOn);



&#x20; // Buzzer alert: 1 second ON / 1 second OFF

&#x20; if ((leftOn || rightOn) \&\& !muted) {



&#x20;   unsigned long currentTime = millis();



&#x20;   if (currentTime - previousBuzzerTime >= 1000) {

&#x20;     previousBuzzerTime = currentTime;

&#x20;     buzzerState = !buzzerState;

&#x20;   }



&#x20;   if (buzzerState) {

&#x20;     analogWrite(buzzer, 255);

&#x20;   } else {

&#x20;     analogWrite(buzzer, 0);

&#x20;   }



&#x20; } else {

&#x20;   analogWrite(buzzer, 0);

&#x20;   buzzerState = false;

&#x20;   previousBuzzerTime = millis();

&#x20; }



&#x20; // Serial Monitor

&#x20; Serial.print("L: ");

&#x20; Serial.print(l);

&#x20; Serial.print(" cm   R: ");

&#x20; Serial.print(r);

&#x20; Serial.print(" cm   ");



&#x20; Serial.println(muted ? "MUTED" : "Alert Active");



&#x20; delay(100);

}

