#include <cvzone.h>
#include <Servo.h>

Servo LS_SERVO;
Servo RS_SERVO;
Servo HS_SERVO;

const int LS_PIN = 8;
const int RS_PIN = 9;
const int HS_PIN = 10;

SerialData serialData(3,3);
int valsRec[3];

void setup() {
  // put your setup code here, to run once:
  serialData.begin();

  LS_SERVO.attach(LS_PIN);
  RS_SERVO.attach(RS_PIN);
  HS_SERVO.attach(HS_PIN);

}

void loop() {
  // put your main code here, to run repeatedly:
  serialData.Get(valsRec);

  LS_SERVO.write(valsRec[0]);
  RS_SeRVO.write(valsRec[1]);
  HS_SERVO.write(valsRec[2]);
}
