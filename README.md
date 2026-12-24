# TurtleBot3 Otonom Navigasyon Sistemi

ROS 2 Humble ve TurtleBot3 Burger kullanılarak geliştirilen bu proje, SLAM ile oluşturulan harita üzerinde belirlenen beş hedef noktasına sırasıyla otonom olarak ulaşmayı amaçlamaktadır.

Robotun hedef noktalarına gönderilmesi ve navigasyon sonuçlarının takip edilmesi için **Nav2 Simple Commander – BasicNavigator** kullanılmıştır.

## Proje Hakkında

Bu çalışmada öncelikle TurtleBot3 simülasyonu Gazebo ortamında başlatılmış ve Cartographer SLAM kullanılarak çalışma alanının haritası oluşturulmuştur.

Oluşturulan harita kaydedildikten sonra ROS 2 Python paketi geliştirilmiştir. Hedef noktalarının koordinatları YAML dosyasında tanımlanmış ve robotun bu noktalara sırasıyla gitmesi sağlanmıştır.

Her hedef noktasına ulaşıldığında navigasyon sonucu terminal üzerinden raporlanmaktadır. Ayrıca görev sonunda başarılı ve başarısız hedeflerin sayısı gösterilmektedir.

## Kullanılan Teknolojiler

- Ubuntu 22.04
- ROS 2 Humble
- Python
- TurtleBot3 Burger
- Gazebo
- Cartographer SLAM
- Nav2 Navigation Stack
- Nav2 Simple Commander
- RViz2
- YAML

## Proje Dosya Yapısı

```text
tb3_gezgin_py/
├── config/
│   └── waypoints.yaml
├── maps/
│   ├── map.pgm
│   └── map.yaml
├── ekran_goruntuleri/
│   ├── slam_haritasi.png
│   ├── nav2_rviz.png
│   └── hedef_sonuclari.png
├── tb3_gezgin_py/
│   ├── __init__.py
│   └── gezgin_node.py
├── resource/
│   └── tb3_gezgin_py
├── test/
├── package.xml
├── setup.cfg
├── setup.py
└── README.md
```

## 1. Projeyi İndirme

Öncelikle ROS 2 workspace oluşturun:

```bash
mkdir -p ~/robotik/ros2_ws/src
```

Workspace'in `src` klasörüne geçin:

```bash
cd ~/robotik/ros2_ws/src
```

Projeyi GitHub üzerinden klonlayın:

```bash
git clone https://github.com/canonacan/tb3_gezgin_py.git
```

## 2. Gerekli Bağımlılıklar

Projenin çalıştırılabilmesi için Ubuntu 22.04 üzerinde ROS 2 Humble kurulu olmalıdır.

ROS 2 ortamını yükleyin:

```bash
source /opt/ros/humble/setup.bash
```

Gerekli paketleri kurun:

```bash
sudo apt update

sudo apt install \
ros-humble-nav2-simple-commander \
ros-humble-geometry-msgs \
ros-humble-turtlebot3-gazebo \
ros-humble-turtlebot3-navigation2 \
ros-humble-turtlebot3-cartographer
```

TurtleBot3 modelini seçin:

```bash
export TURTLEBOT3_MODEL=burger
```

## 3. Paketi Derleme

Workspace dizinine geçin:

```bash
cd ~/robotik/ros2_ws
```

ROS 2 ortamını yükleyin:

```bash
source /opt/ros/humble/setup.bash
```

Paketi derleyin:

```bash
colcon build --packages-select tb3_gezgin_py
```

Derleme tamamlandıktan sonra workspace ortamını yükleyin:

```bash
source install/setup.bash
```

## 4. Gazebo Simülasyonunu Başlatma

Yeni bir terminal açın ve ROS 2 ortamını yükleyin:

```bash
source /opt/ros/humble/setup.bash
export TURTLEBOT3_MODEL=burger
```

TurtleBot3 World simülasyonunu başlatın:

```bash
ros2 launch turtlebot3_gazebo turtlebot3_world.launch.py
```

## 5. SLAM ile Harita Oluşturma

Yeni bir terminal açarak ROS 2 ortamını yükleyin ve Cartographer SLAM sistemini başlatın:

```bash
source /opt/ros/humble/setup.bash
export TURTLEBOT3_MODEL=burger

ros2 launch turtlebot3_cartographer cartographer.launch.py use_sim_time:=True
```

Robotu teleop kullanarak çalışma alanında hareket ettirin ve haritanın oluşturulmasını sağlayın.

Haritayı kaydetmek için:

```bash
ros2 run nav2_map_server map_saver_cli -f ~/map
```

Oluşturulan `map.pgm` ve `map.yaml` dosyalarını projenin `maps/` klasörüne kopyalayın.

> Bu projede harita önceden oluşturulmuş ve depo içerisinde paylaşılmıştır. Mevcut haritayı kullanmak için tekrar SLAM çalıştırmanız gerekmez.

## 6. Hedef Noktalarının Tanımlanması

Robotun ziyaret edeceği beş hedef noktası `config/waypoints.yaml` dosyasında tanımlanmıştır.

```yaml
gezgin_node:
  ros__parameters:
    wp1: [2.016, 2.471, 0.0]
    wp2: [3.779, 0.981, 0.0]
    wp3: [2.429, -1.312, 0.0]
    wp4: [1.598, 1.010, 0.0]
    wp5: [0.311, -0.596, 0.0]
```

Koordinatlar metre cinsindendir ve `map` referans çerçevesinde tanımlanmıştır.

Her hedef noktası üç değer içerir:

- `x`: Hedefin yatay konumu.
- `y`: Hedefin dikey konumu.
- `yaw`: Robotun hedefteki yönelimi (radyan).

## 7. Nav2 ve RViz2'yi Başlatma

Gazebo simülasyonu çalışırken yeni bir terminal açın.

ROS 2 ve workspace ortamını yükleyin:

```bash
source /opt/ros/humble/setup.bash
source ~/robotik/ros2_ws/install/setup.bash

export TURTLEBOT3_MODEL=burger
```

Nav2 sistemini, proje içerisinde bulunan harita ile başlatın:

```bash
ros2 launch turtlebot3_navigation2 navigation2.launch.py \
use_sim_time:=True \
map:=$(ros2 pkg prefix tb3_gezgin_py)/share/tb3_gezgin_py/maps/map.yaml
```

RViz2 üzerinde robotun başlangıç konumunu **2D Pose Estimate** aracıyla belirleyin.

## 8. Otonom Navigasyonu Çalıştırma

Gazebo ve Nav2 çalışır durumdayken yeni bir terminal açın:

```bash
cd ~/robotik/ros2_ws

source /opt/ros/humble/setup.bash
source install/setup.bash
```

Otonom navigasyon düğümünü çalıştırın:

```bash
ros2 run tb3_gezgin_py gezgin --ros-args \
--params-file src/tb3_gezgin_py/config/waypoints.yaml
```

Python düğümü `BasicNavigator` aracılığıyla hedef noktalarını sırayla navigasyon sistemine gönderir.

Robotun hedef noktalarına ulaşma durumu terminal üzerinden takip edilir.

## 9. Test Sonuçları

Geliştirilen sistem TurtleBot3 Gazebo simülasyonu üzerinde test edilmiştir.

Test sonucunda:

- Nav2 başarıyla başlatılmıştır.
- Robotun başlangıç konumu AMCL ile belirlenmiştir.
- YAML dosyasında tanımlanan beş hedef noktası sırasıyla gönderilmiştir.
- Robot beş hedef noktasının tamamına başarıyla ulaşmıştır.
- Her hedef için başarı mesajı terminale yazdırılmıştır.
- Görev sonunda genel sonuç raporu oluşturulmuştur.

**Test sonucu: 5/5 hedef başarılı.**

## 10. Ekran Görüntüleri

Projenin geliştirme ve test aşamalarına ait ekran görüntüleri `ekran_goruntuleri/` klasöründe bulunmaktadır.

| Görsel | Açıklama |
|---|---|
| `slam_haritasi.png` | Cartographer SLAM ile oluşturulan çalışma alanı haritası |
| `nav2_rviz.png` | Nav2 ve RViz2 navigasyon görünümü |
| `hedef_sonuclari.png` | Beş hedefin başarıyla tamamlandığını gösteren terminal çıktısı |

## Geliştirici

**Muhammed Can Önaçan**

Konya Teknik Üniversitesi – Yazılım Mühendisliği
