import numpy as np
import matplotlib.pyplot as plt

# ==========================================
# 1. Device and Physical Constants
# ==========================================
q = 1.602e-19           # Electron charge (C)
eps_0 = 8.854e-14       # Permittivity of free space (F/cm)
eps_ox = 3.9 * eps_0     # Oxide permittivity (F/cm)
eps_si = 11.7 * eps_0    # Silicon permittivity (F/cm)
k_B = 1.38e-23          # Boltzmann constant (J/K)
T = 300                 # Temperature (K)
V_t = 0.0259            # Thermal voltage at 300K (V)
n_i = 1.5e10            # Intrinsic carrier concentration (cm^-3)

# Given Parameters
t_ox = 10e-7            # Oxide thickness: 10 nm -> cm
N_A = 1e16              # Substrate doping (cm^-3)
Q_F = 1e12              # Fixed oxide charge (cm^-2)
W = 4.0e-4              # Width: 4 um -> cm
L = 0.18e-4             # Length: 0.18 um -> cm
mu_0 = 400              # Low-field mobility (cm^2/V-s)
phi_m = 4.1             # Aluminum work function (eV)
chi_si = 4.05           # Silicon electron affinity (eV)
E_g = 1.12              # Silicon bandgap (eV)

# SPICE Level 3 Specific Parameters
v_sat = 1.0e7           # Saturation velocity (cm/s)
theta = 0.1             # Mobility degradation coefficient (1/V)

# ==========================================
# 2. Parameter Extraction
# ==========================================
C_ox = eps_ox / t_ox    # F/cm^2

# Fermi potential
phi_f = V_t * np.log(N_A / n_i) # V

# Work function difference (Metal - Semiconductor)
phi_s = chi_si + (E_g / 2) + phi_f
phi_ms = phi_m - phi_s

# Flatband voltage and Body-effect coefficient
V_fb = phi_ms - (q * Q_F / C_ox)
gamma = np.sqrt(2 * q * eps_si * N_A) / C_ox

# Threshold Voltage (zero body bias V_BS = 0)
V_th = V_fb + 2 * phi_f + gamma * np.sqrt(2 * phi_f)

# Short-channel bulk factor (Alpha)
alpha = 1.0 + (gamma / (2.0 * np.sqrt(2 * phi_f)))

# ==========================================
# 3. $I_D - V_{DS}$ Calculation Routine
# ==========================================
V_ds_vals = np.linspace(0, 4.0, 400) # V_DS sweep from 0 to 4 V
V_gs_list = [1.0, 2.0, 3.0]

plt.figure(figsize=(9, 6))

for V_gs in V_gs_list:
    I_d_list = []
    
    if V_gs <= V_th:
        I_d_list = np.zeros_like(V_ds_vals)
    else:
        # Effective mobility with vertical field degradation
        mu_eff = mu_0 / (1.0 + theta * (V_gs - V_th))
        
        # Velocity saturation parameter
        E_crit = (2.0 * v_sat) / mu_eff
        
        # Level 3 Saturation Voltage calculation
        V_gt = V_gs - V_th
        V_dsat = (V_gt * E_crit * L) / (alpha * E_crit * L + V_gt)
        
        # Conductance factor
        beta = (W / L) * mu_eff * C_ox
        
        for V_ds in V_ds_vals:
            if V_ds < V_dsat:
                # Linear / Triode region with mobility velocity reduction
                numerator = beta * ((V_gs - V_th) * V_ds - (alpha / 2.0) * (V_ds ** 2))
                denominator = 1.0 + (V_ds / (E_crit * L))
                I_d = numerator / denominator
            else:
                # Saturation region
                I_d = (beta * ((V_gs - V_th) * V_dsat - (alpha / 2.0) * (V_dsat ** 2))) / (1.0 + (V_dsat / (E_crit * L)))
                
            I_d_list.append(I_d * 1e3)  # Convert to mA

    plt.plot(V_ds_vals, I_d_list, linewidth=2.5, label=f'$V_{{GS}}$ = {V_gs} V')

# ==========================================
# 4. Plot Formatting & Saving
# ==========================================
plt.title('MOSFET $I_D - V_{DS}$ Characteristics (SPICE Level 3)', fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Drain-to-Source Voltage, $V_{DS}$ (V)', fontsize=12, labelpad=10)
plt.ylabel('Drain Current, $I_D$ (mA)', fontsize=12, labelpad=10)
plt.legend(title='Gate-Source Voltage', loc='upper left', fontsize=11)
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()

# Save image at required resolution
plt.savefig('mosfet_level3_id_vds.png', dpi=350)
plt.show()