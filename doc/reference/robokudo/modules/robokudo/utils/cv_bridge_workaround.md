[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.utils.cv_bridge_workaround`

- **Source:** [`robokudo/src/robokudo/utils/cv_bridge_workaround.py`](../../../../../../robokudo/src/robokudo/utils/cv_bridge_workaround.py) (280 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 5 total functions/methods (5 active, 0 test-only, 0 unreferenced)

## Overview

Implements `CVBridgeWorkaround`, a pure-NumPy/OpenCV drop-in replacement for `cv_bridge.CvBridge` (`imgmsg_to_cv2`, `cv2_to_imgmsg`) supporting named and generic ROS image encodings (`bgr8`, `rgb8`, `mono8`, `mono16`, `16UC1`, `32FC1`, etc.), endianness normalization, and row-stride validation.

> **Module docstring:** Image conversions between ROS image messages and OpenCV arrays, in place of
`cv_bridge.CvBridge`, for the encodings RoboKudo's camera pipelines use:

`CVBridgeWorkaround.imgmsg_to_cv2` and `CVBridgeWorkaround.cv2_to_imgmsg`.

## Contents

- **Classes:** [`CVBridgeWorkaround`](#class-cvbridgeworkaround) (5 methods)

## Classes

### Class `CVBridgeWorkaround`

**Source:** [`robokudo/src/robokudo/utils/cv_bridge_workaround.py:L32-L280`](../../../../../../robokudo/src/robokudo/utils/cv_bridge_workaround.py#L32-L280) | **Class references:** 7 prod, 26 test

Subset replacement for `cv_bridge.CvBridge`.

The API is intentionally close to cv_bridge for drop-in usage in existing code
paths.

#### `CVBridgeWorkaround.imgmsg_to_cv2`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/cv_bridge_workaround.py:L70-L109`](../../../../../../robokudo/src/robokudo/utils/cv_bridge_workaround.py#L70-L109) (40 LOC)

```python
def imgmsg_to_cv2(self, *, img_msg: Image, desired_encoding: str='passthrough') -> npt.NDArray
```

**Explanation:** Converts a ROS 2 `sensor_msgs.msg.Image` into a NumPy/OpenCV array without depending on binary `cv_bridge`. Decodes raw bytes via `_decode_image_message` and returns directly for `passthrough` or matching encodings; converts `rgb8`, `bgra8`, `rgba8`, and `mono8`/`8uc1` into `bgr8` via OpenCV color conversions, casts single-channel images to `np.float32` for `32fc1` (raising `CVBridgeImageConversionError` for multi-channel inputs), and raises `ValueError` or `CVBridgeUnsupportedTargetEncoding` on unsupported conversions.

**Contract (Docstring):** Convert ROS `sensor_msgs/Image` to a NumPy/OpenCV image.

**Parameters:**
- `img_msg`: `Image`
- `desired_encoding`: `str` = `'passthrough'`

**Returns:** `npt.NDArray`

**Implementation Details:**
- Key calls: `CVBridgeUnsupportedTargetEncoding`, `CVBridgeImageConversionError`, `image.astype`, `cv2.cvtColor`, `ValueError`, `desired_encoding.strip().lower`, `desired_encoding.strip`, `img_msg.encoding.strip().lower`, `img_msg.encoding.strip`, `self._decode_image_message`
- Raises: `CVBridgeImageConversionError`; `CVBridgeUnsupportedTargetEncoding`; `ValueError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 12)
- Intra-package callers: `robokudo/src/robokudo/io/camera_interface.py:785 (CameraFrame.from_messages)`, `robokudo/src/robokudo/io/camera_interface.py:794 (CameraFrame.from_messages)`, `robokudo/src/robokudo/io/rectified_depth_camera_interface.py:166 (RectifiedDepthFrame.millimeter_depth)`, `robokudo/src/robokudo/io/rectified_depth_camera_interface.py:389 (RectifiedDepthCameraInterface._store_rectified_frame)`, `robokudo/src/robokudo/utils/type_conversion.py:191 (convert_ros_to_cv_image)`
- Test references: `test/robokudo_test/test_datastructures.py:43 (test_shared_encoding_preserves_ros_image)`, `test/robokudo_test/test_utils_cv_bridge_workaround.py:62 (TestCVBridgeWorkaround.test_imgmsg_to_cv2_rgb8_to_bgr8)`, `test/robokudo_test/test_utils_cv_bridge_workaround.py:80 (TestCVBridgeWorkaround.test_imgmsg_to_cv2_handles_row_padding)`, `test/robokudo_test/test_utils_cv_bridge_workaround.py:98 (TestCVBridgeWorkaround.test_imgmsg_to_cv2_handles_bigendian_uint16)`, `test/robokudo_test/test_utils_cv_bridge_workaround.py:115 (TestCVBridgeWorkaround.test_imgmsg_to_cv2_rejects_invalid_ros_image_shape)` (+7 more)

#### `CVBridgeWorkaround.cv2_to_imgmsg`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/cv_bridge_workaround.py:L111-L153`](../../../../../../robokudo/src/robokudo/utils/cv_bridge_workaround.py#L111-L153) (43 LOC)

```python
def cv2_to_imgmsg(self, *, cv_image: npt.NDArray, encoding: str='passthrough') -> Image
```

**Explanation:** Serializes a 2D or 3D NumPy/OpenCV array into a ROS 2 `sensor_msgs.msg.Image` message. Validates dimensionality (`CVBridgeImageShapeError`), normalizes memory to C-contiguous native byte order, infers the ROS encoding via `_infer_ros_encoding_from_cv_image` when `passthrough` is given or validates dtype/channel count against `_encoding_to_dtype_channels` (raising `ValueError` on mismatch), and populates `height`, `width`, `encoding`, `is_bigendian`, row `step`, and `data` bytes.

**Contract (Docstring):** Convert a NumPy/OpenCV image to ROS `sensor_msgs/Image`.

**Parameters:**
- `cv_image`: `npt.NDArray`
- `encoding`: `str` = `'passthrough'`

**Returns:** `Image`

**Implementation Details:**
- Key calls: `np_image.tobytes`, `int`, `Image`, `requested_encoding.lower`, `self._infer_ros_encoding_from_cv_image`, `self._encoding_to_dtype_channels`, `np.dtype`, `ValueError`, `encoding.strip`, `np_image.byteswap().view` (+5 more)
- Raises: `CVBridgeImageShapeError`; `ValueError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 14)
- Intra-package callers: `robokudo/src/robokudo/utils/type_conversion.py:203 (convert_cv_to_ros_image)`
- Test references: `test/robokudo_test/test_camera_interface_observation.py:1117 (test_rgb_only_reader_keeps_receiving_after_an_undecodable_frame)`, `test/robokudo_test/test_camera_interface_observation.py:1142 (TestCameraFrameFromMessages.test_decodes_color_and_depth_images)`, `test/robokudo_test/test_camera_interface_observation.py:1147 (TestCameraFrameFromMessages.test_decodes_color_and_depth_images)`, `test/robokudo_test/test_camera_interface_observation.py:1160 (TestCameraFrameFromMessages.test_frame_without_depth_image_has_no_depth)`, `test/robokudo_test/test_datastructures.py:39 (test_shared_encoding_preserves_ros_image)` (+9 more)

#### `CVBridgeWorkaround._encoding_to_dtype_channels`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/cv_bridge_workaround.py:L156-L186`](../../../../../../robokudo/src/robokudo/utils/cv_bridge_workaround.py#L156-L186) (31 LOC)

```python
@classmethod
def _encoding_to_dtype_channels(cls, *, encoding: str) -> tuple[np.dtype, int]
```

**Explanation:** Maps a ROS image encoding string (either named encodings in `_ENCODING_TO_DTYPE_CHANNELS` like `bgr8` or OpenCV-style generic encodings matching `_GENERIC_ENCODING_RE` like `16UC1` or `32FC3`) to `(np.dtype, channel_count)`. Raises `CVBridgeUnsupportedEncoding` if the encoding string is unrecognized or maps to an unsupported bit-depth/signedness pair.

**Parameters:**
- `encoding`: `str` — A ROS image encoding, named such as `bgr8` or generic such as `16UC1`.

**Returns:** `tuple[np.dtype, int]` — The NumPy dtype of one channel and the number of channels.

**Implementation Details:**
- Key calls: `np.dtype`, `int`, `CVBridgeUnsupportedEncoding`, `dtype_map.get`, `kind.lower`, `match.groups`, `cls._GENERIC_ENCODING_RE.match`, `encoding.strip().lower`, `encoding.strip`
- Raises: `CVBridgeUnsupportedEncoding` (If the encoding is neither.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/utils/cv_bridge_workaround.py:134 (CVBridgeWorkaround.cv2_to_imgmsg)`, `robokudo/src/robokudo/utils/cv_bridge_workaround.py:199 (CVBridgeWorkaround._decode_image_message)`

#### `CVBridgeWorkaround._decode_image_message`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/cv_bridge_workaround.py:L189-L231`](../../../../../../robokudo/src/robokudo/utils/cv_bridge_workaround.py#L189-L231) (43 LOC)

```python
@classmethod
def _decode_image_message(cls, *, msg: Image) -> npt.NDArray
```

**Explanation:** Decodes raw binary pixel data from a ROS `sensor_msgs.msg.Image` into a native-endian 2D `(H, W)` or 3D `(H, W, C)` NumPy array while honoring row padding (`msg.step`). Validates positive image dimensions (`CVBridgeROSImageShapeError`), sufficient row stride (`CVBridgeROSImageStepError`), and sufficient payload length (`CVBridgeROSImagePayloadError`), strips per-row padding bytes before viewing with endian-aware `msg_dtype`, reshapes, and byteswaps non-native endianness back to native byte order.

**Parameters:**
- `msg`: `Image` — A ROS image message.

**Returns:** `npt.NDArray` — The image as an array of height × width, with a third axis for more than one channel.

**Implementation Details:**
- Key calls: `decoded.byteswap().view`, `decoded.byteswap`, `decoded.reshape`, `int`, `raw.view`, `raw.reshape`, `np.frombuffer`, `len`, `CVBridgeROSImagePayloadError`, `CVBridgeROSImageStepError` (+3 more)
- Raises: `CVBridgeROSImagePayloadError` (If the data is shorter than the rows.); `CVBridgeROSImageShapeError` (If the image has no pixels.); `CVBridgeROSImageStepError` (If a row is shorter than its pixels.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/utils/cv_bridge_workaround.py:76 (CVBridgeWorkaround.imgmsg_to_cv2)`

#### `CVBridgeWorkaround._infer_ros_encoding_from_cv_image`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/cv_bridge_workaround.py:L234-L280`](../../../../../../robokudo/src/robokudo/utils/cv_bridge_workaround.py#L234-L280) (47 LOC)

```python
@classmethod
def _infer_ros_encoding_from_cv_image(cls, *, cv_image: npt.NDArray) -> str
```

**Explanation:** Infers the canonical ROS image encoding string from a 2D or 3D NumPy array's channel count and `dtype`. Returns `mono8`/`mono16` for single-channel unsigned 8/16-bit arrays, `bgr8`/`bgra8` for 3/4-channel `uint8` arrays (OpenCV convention), or generic OpenCV-style strings (`8UC<c>`, `8SC<c>`, `16UC<c>`, `16SC<c>`, `32SC<c>`, `32FC<c>`, `64FC<c>`), raising `CVBridgeImageShapeError` or `CVBridgeUnsupportedImageData` for unsupported shapes or dtypes.

**Parameters:**
- `cv_image`: `npt.NDArray` — A two- or three-dimensional OpenCV image.

**Returns:** `str` — The ROS image encoding matching its channel count and dtype.

**Implementation Details:**
- Key calls: `CVBridgeUnsupportedImageData`, `str`, `int`, `CVBridgeImageShapeError`
- Raises: `CVBridgeImageShapeError` (If the image has another number of dimensions.); `CVBridgeUnsupportedImageData`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/utils/cv_bridge_workaround.py:132 (CVBridgeWorkaround.cv2_to_imgmsg)`
