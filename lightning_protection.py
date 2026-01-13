from dataclasses import dataclass
from math import sqrt
from typing import Literal, Dict, Any


@dataclass
class LightningProtectionResult:
    """Data class to store lightning protection calculation results."""
    N: float  # Expected annual number of lightning strikes
    protection_type: Literal['A', 'B']  # Protection type
    h: float  # Lightning rod height
    h0: float  # Reference height
    R0: float  # Protection radius at ground level
    Rx: float  # Protection radius at building height
    Rx_geom: float  # Maximum horizontal distance


def calculate_lightning_protection(
    S: float, 
    L: float, 
    hx: float, 
    n: float
) -> LightningProtectionResult:
    """
    Calculate lightning protection parameters for a building.
    
    Parameters:
    -----------
    S : float
        Building width in meters
    L : float
        Building length in meters
    hx : float
        Building height in meters
    n : float
        Lightning strike density (strikes per km² per year)
    
    Returns:
    --------
    LightningProtectionResult
        Dataclass containing all calculation results
    """
    # Step 1: Calculate expected annual number of lightning strikes
    N = (S + 6 * hx) * (L + 6 * hx) * n * 1e-6
    
    # Step 2: Select protection type
    protection_type = 'A' if N >= 1 else 'B'
    
    # Step 3: Calculate maximum horizontal distance (Pythagorean theorem)
    Rx_geom = sqrt(L**2 + S**2)
    
    # Step 4: Calculate lightning rod height
    h = Rx_geom + 1.63 * hx / 1.5
    
    # Step 5: Apply formulas based on protection type
    if protection_type == 'A':
        h0 = 0.85 * h
        R0 = (1.1 - 0.02 * h) * h
        Rx = (1.1 - 0.02 * h) * (h - hx / 0.85)
    else:  # Type B
        h0 = 0.92 * h
        R0 = 1.5 * h
        Rx = 1.5 * (h - hx / 0.92)
    
    # Create and return result object
    return LightningProtectionResult(
        N=round(N, 4),
        protection_type=protection_type,
        h=round(h, 2),
        h0=round(h0, 2),
        R0=round(R0, 2),
        Rx=round(Rx, 2),
        Rx_geom=round(Rx_geom, 2)
    )


def format_result_for_telegram(result: LightningProtectionResult) -> str:
    """
    Hisoblash natijalarini Telegram xabari uchun formatlash.
    
    Parametrlar:
    -----------
    result : LightningProtectionResult
        Hisoblash natijalari
    
    Qaytaradi:
    --------
    str
        Telegram uchun formatlangan xabar
    """
    return (
        "⚡ *Chaqmoqdan Himoya Hisobi Natijalari*\n\n"
        f"*Yiliga kutilayotgan zarbalar soni (N):* {result.N}\n"
        f"*Himoya turi:* {result.protection_type}\n"
        f"*Chaqmoq tutgich balandligi (h):* {result.h} m\n"
        f"*Hisobiy balandlik (h0):* {result.h0} m\n"
        f"*Yer sathidagi himoya radiusi (R0):* {result.R0} m\n"
        f"*Bino balandligidagi himoya radiusi (Rx):* {result.Rx} m\n"
        f"*Maksimal gorizontal masofa (Rx_geom):* {result.Rx_geom} m"
    )

def get_result_dict(result: LightningProtectionResult) -> Dict[str, Any]:
    """
    Convert result to dictionary for JSON serialization.
    
    Parameters:
    -----------
    result : LightningProtectionResult
        Calculation results
    
    Returns:
    --------
    Dict[str, Any]
        Dictionary representation of results
    """
    return {
        'N': result.N,
        'protection_type': result.protection_type,
        'h': result.h,
        'h0': result.h0,
        'R0': result.R0,
        'Rx': result.Rx,
        'Rx_geom': result.Rx_geom
    }