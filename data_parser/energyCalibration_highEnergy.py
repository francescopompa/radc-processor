"""
Energy calibration utilities for pulse-area conversion.

Python port of energyCalibration.C. Channel numbers are 0-based integers.

Usage:
    from energy_calibration import area_adcc_to_kev, area_adcc_to_kev_lin_quad_lin

    energy = area_adcc_to_kev(area_adcc=1500.0, channel_number=5)
"""


# ---------------------------------------------------------------------------
# ADCC -> mVns conversion coefficients
# ---------------------------------------------------------------------------
def adc_to_mv_coeff(channel_number):
    """Return (offset, scale) for the given channel."""
    if channel_number < 8:
        return 13.0, 31.06
    elif channel_number < 16:
        return 19.0, 30.68
    elif channel_number < 24:
        return 19.0, 31.07
    elif channel_number < 32:
        return 14.06, 30.07
    else:
        return 18.0, 30.66


# ---------------------------------------------------------------------------
# Energy calibration coefficients: (alpha, S0) per channel
# Energy (keV) = alpha * (S + S0), where S is in mVns
# ---------------------------------------------------------------------------
ENERGY_CALIB_COEFF = [
    (0.124756, 51.5058),   # Channel 0
    (0.123146, 46.3958),   # Channel 1
    (0.126131, 66.81),     # Channel 2
    (0.128466, 54.2542),   # Channel 3
    (0.125103, 49.2023),   # Channel 4
    (0.120336, 69.5722),   # Channel 5
    (0.12635, 47.2151),    # Channel 6
    (0.12765, 36.5972),    # Channel 7
    (0.12959, 64.1072),    # Channel 8
    (0.122997, 54.3019),   # Channel 9
    (0.121146, 53.6539),   # Channel 10
    (0.125437, 70.4054),   # Channel 11
    (0.120906, 60.5456),   # Channel 12
    (0.128473, 52.2769),   # Channel 13
    (0.123234, 61.6011),   # Channel 14
    (0.122963, 58.5445),   # Channel 15
    (0.124852, 55.1123),   # Channel 16
    (0.115523, 79.7341),   # Channel 17
    (0.125975, 48.028),    # Channel 18
    (0.129395, 57.2572),   # Channel 19
    (0.122451, 73.2493),   # Channel 20
    (0.124219, 62.9145),   # Channel 21
    (0.127453, 45.1785),   # Channel 22
    (0.125972, 70.6035),   # Channel 23
    (0.121713, 80.6041),   # Channel 24
    (0.122635, 69.8309),   # Channel 25
    (0.122273, 63.4029),   # Channel 26
    (0.122832, 70.1198),   # Channel 27
    (0.120652, 70.6894),   # Channel 28
    (0.121811, 69.3273),   # Channel 29
    (0.123323, 74.9698),   # Channel 30
    (0.122473, 74.7775),   # Channel 31
    (0.127547, 64.8153),   # Channel 32
    (0.120446, 92.7337),   # Channel 33
    (0.124013, 75.1299),   # Channel 34
    (0.124561, 66.2213),   # Channel 35
]


# ---------------------------------------------------------------------------
# Transition region boundaries in pulse area (mVns): (Tl208 CE, AmBe DE)
# ---------------------------------------------------------------------------
TRANSITION_REGION = [
    (19331.586, 26856.026),   # Channel 0
    (19533.118, 26321.913),   # Channel 1
    (18876.575, 25911.261),   # Channel 2
    (18639.299, 26137.385),   # Channel 3
    (19341.561, 26476.051),   # Channel 4
    (19613.161, 25574.713),   # Channel 5
    (18954.078, 27662.934),   # Channel 6
    (18896.377, 26408.111),   # Channel 7
    (18507.286, 25058.903),   # Channel 8
    (19466.38, 26935.032),    # Channel 9
    (19980.739, 27819.298),   # Channel 10
    (18946.85, 25580.608),    # Channel 11
    (19934.601, 27536.328),   # Channel 12
    (18751.695, 26184.969),   # Channel 13
    (19484.336, 27073.4),     # Channel 14
    (19475.49, 27096.12),     # Channel 15
    (19269.636, 27015.938),   # Channel 16
    (21036.647, 29754.821),   # Channel 17
    (18878.732, 25426.48),    # Channel 18
    (18577.019, 25977.981),   # Channel 19
    (19584.287, 27548.723),   # Channel 20
    (19369.865, 26908.927),   # Channel 21
    (18787.907, 26301.401),   # Channel 22
    (18890.179, 26534.148),   # Channel 23
    (19558.157, 26878.839),   # Channel 24
    (19448.735, 27474.736),   # Channel 25
    (19735.316, 28289.816),   # Channel 26
    (19114.919, 25202.988),   # Channel 27
    (19803.957, 27583.031),   # Channel 28
    (19418.084, 27252.832),   # Channel 29
    (19370.203, 26704.668),   # Channel 30
    (19572.817, 27249.455),   # Channel 31
    (18595.698, 26247.237),   # Channel 32
    (19837.238, 27641.838),   # Channel 33
    (19244.285, 26578.837),   # Channel 34
    (19336.458, 27037.655),   # Channel 35
]


# ---------------------------------------------------------------------------
# Lin-Quad-Lin parameters per channel: (alpha, beta, theta)
# ---------------------------------------------------------------------------
PARAM_LIN_QUAD_LIN = [
    (6.42156, 0.124767, 0.130317),   # Channel 0
    (5.71146, 0.123151, 0.152063),   # Channel 1
    (8.42632, 0.126132, 0.144823),   # Channel 2
    (6.9671, 0.128471, 0.134898),    # Channel 3
    (6.14996, 0.125118, 0.136581),   # Channel 4
    (8.37084, 0.120339, 0.200635),   # Channel 5
    (5.97672, 0.126322, 0.117257),   # Channel 6
    (4.66877, 0.127658, 0.128827),   # Channel 7
    (8.3065, 0.129594, 0.151605),    # Channel 8
    (6.67639, 0.123004, 0.140324),   # Channel 9
    (6.49792, 0.121152, 0.123969),   # Channel 10
    (8.82885, 0.125444, 0.16549),    # Channel 11
    (7.31466, 0.120922, 0.128548),   # Channel 12
    (6.7158, 0.128474, 0.138908),    # Channel 13
    (7.58956, 0.12324, 0.129154),    # Channel 14
    (7.19452, 0.122975, 0.129922),   # Channel 15
    (6.87821, 0.124861, 0.125435),   # Channel 16
    (9.2108, 0.115524, 0.107054),    # Channel 17
    (6.03937, 0.126005, 0.153889),   # Channel 18
    (7.40737, 0.129399, 0.138249),   # Channel 19
    (8.96888, 0.122452, 0.127849),   # Channel 20
    (7.81363, 0.124222, 0.138175),   # Channel 21
    (5.75561, 0.127461, 0.132529),   # Channel 22
    (8.89244, 0.125977, 0.134102),   # Channel 23
    (9.80749, 0.12172, 0.149354),    # Channel 24
    (8.56298, 0.122637, 0.125722),   # Channel 25
    (7.75244, 0.122273, 0.110319),   # Channel 26
    (8.61077, 0.122838, 0.200162),   # Channel 27
    (8.52549, 0.120661, 0.12879),    # Channel 28
    (8.44344, 0.121813, 0.137924),   # Channel 29
    (9.24168, 0.123335, 0.139065),   # Channel 30
    (9.15765, 0.122473, 0.130084),   # Channel 31
    (8.26556, 0.12755, 0.132177),    # Channel 32
    (11.1635, 0.120461, 0.127555),   # Channel 33
    (9.31521, 0.124019, 0.14351),    # Channel 34
    (8.24802, 0.124562, 0.130724),   # Channel 35
]


# ---------------------------------------------------------------------------
# Conversion functions
# ---------------------------------------------------------------------------
def area_adcc_to_mvns(area_adcc, channel_number):
    """Convert pulse area in ADCC to pulse area in mVns."""
    offset, scale = adc_to_mv_coeff(channel_number)
    return ((area_adcc - offset) / scale) * 16.0


def area_adcc_to_kev(area_adcc, channel_number):
    """Convert pulse area in ADCC to energy in keV."""
    area_mvns = area_adcc_to_mvns(area_adcc, channel_number)
    return area_mvns_to_kev(area_mvns, channel_number)


def area_mvns_to_kev(area_mvns, channel_number):
    """Convert pulse area in mVns to energy in keV."""
    alpha, s0 = ENERGY_CALIB_COEFF[channel_number]
    return alpha * (area_mvns + s0)


def area_mvns_to_kev_lin_quad_lin(xx, channel_number):
    """
    Convert pulse area (mVns) to energy (keVee) using the
    Lin-Quad-Lin calibration model. Returns 0 for invalid channels.
    """
    channel_number = int(channel_number)
    if channel_number not in range(36):
        return 0.0

    alpha, beta, theta = PARAM_LIN_QUAD_LIN[channel_number]
    x_low, x_high = TRANSITION_REGION[channel_number]

    x0 = (x_low + x_high) * 0.5      # middle of transition region
    delta = (x_high - x_low) * 0.5   # half-width of transition region

    if xx <= (x0 - delta):
        return alpha + beta * xx
    elif xx >= (x0 + delta):
        return alpha + beta * xx + (theta - beta) * (xx - x0)
    else:
        return (alpha + beta * xx
                + ((theta - beta) / (4.0 * delta)) * (xx - (x0 - delta)) ** 2)


def area_adcc_to_kev_lin_quad_lin(area_adcc, channel_number):
    """
    Convert pulse area (ADCC) to energy (keVee) using the
    Lin-Quad-Lin calibration model.
    """
    area_mvns = area_adcc_to_mvns(area_adcc, channel_number)
    return area_mvns_to_kev_lin_quad_lin(area_mvns, channel_number)