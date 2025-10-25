#!/usr/bin/env python

# ROS Python 클라이언트 라이브러리를 가져옵니다.
import rospy
# 이미지 메시지 타입 (sensor_msgs/Image)을 가져옵니다.
from sensor_msgs.msg import Image
# ROS 이미지 메시지를 OpenCV 이미지로 변환하기 위한 도구를 가져옵니다.
from cv_bridge import CvBridge, CvBridgeError
# 이미지 처리를 위한 OpenCV 라이브러리를 가져옵니다.
import cv2

# CvBridge 객체를 생성합니다.
bridge = CvBridge()

# 이미지 메시지를 받을 때 호출되는 콜백 함수입니다.
def image_callback(data):
    try:
        # ROS 이미지 메시지를 OpenCV 이미지(numpy 배열)로 변환합니다.
        # "bgr8"은 8비트 BGR 컬러 이미지를 의미합니다.
        cv_image = bridge.imgmsg_to_cv2(data, "bgr8")
    except CvBridgeError as e:
        # 변환 중 오류가 발생하면 출력합니다.
        print(e)
        return

    # ----------------------------------------------------
    # 받은 이미지 데이터를 원하는 방식으로 처리하고 출력합니다.
    # ----------------------------------------------------

    # 1. 터미널에 이미지 크기 출력
    (rows, cols, channels) = cv_image.shape
    # print(f"받은 이미지 크기: {rows}x{cols}")
    
    # 2. 이미지 창에 표시 (선택 사항: 이미지를 시각적으로 확인)
    cv2.imshow("LIMO Camera Feed", cv_image)
    cv2.waitKey(3) # 3ms 대기 (이미지 업데이트 주기)

# 메인 함수
def main():
    # ROS 노드를 초기화하고 이름을 지정합니다.
    rospy.init_node('limo_camera_subscriber', anonymous=True)

    # LIMO 카메라의 이미지 토픽을 구독합니다.
    # LIMO 로봇에 따라 토픽 이름이 다를 수 있습니다. 
    # 일반적인 토픽 이름 예시: '/camera/rgb/image_raw' 또는 '/limo/camera/image_raw'
    image_topic = "/camera/rgb/image_raw" 
    
    # Image 메시지 타입으로 image_topic을 구독하고, 데이터가 오면 image_callback 함수를 호출합니다.
    rospy.Subscriber(image_topic, Image, image_callback)
    
    print(f"[{image_topic}] 토픽을 구독 중입니다. 이미지가 수신되면 창이 뜹니다...")

    try:
        # ROS 이벤트 루프를 시작하여 콜백 함수가 계속 호출되도록 합니다.
        rospy.spin()
    except KeyboardInterrupt:
        print("종료 요청. 노드를 종료합니다.")
    finally:
        # 노드가 종료될 때 OpenCV 창을 닫습니다.
        cv2.destroyAllWindows()

if __name__ == '__main__':
    main()