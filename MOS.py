import numpy as np
import matplotlib.pyplot as plt

# Physical Constants
q = 1.602e-19
eps_0 = 8.854e-14
eps_ox = 3.9 * eps_0
eps_si = 11.7 * eps_0
V_t = 0.0259
n_i = 1.5e10

# Given Device Parameters
t_ox = 10e-7          # 10 nm -> cm
N_A = 1e16            # cm^-3
Q_F = 1e12            # cm^-2
W = 4.0e-4            # 4 um -> cm
L = 0.18e-4           # 0.18 um -> cm
mu_n = 400            # cm^2/V-s
phi_m = 4.1           # eV

# 1. Parameter Calculations
C_ox = eps_ox / t_ox
phi_f = V_t * np.log(N_A / n_i)
phi_s = 4.05 + (1.12 / 2) + phi_f
phi_ms = phi_m - phi_s
V_fb = phi_ms - (q * Q_F / C_ox)
gamma = np.sqrt(2 * q * eps_si * N_A) / C_ox
V_th = V_fb + 2 * phi_f + gamma * np.sqrt(2 * phi_f)

# Device transconductance parameter
Kn = mu_n * C_ox * (W / L) # A/V^2

# 2. Sweep VDS
V_ds_vals = np.linspace(0, 4.0, 200)
V_gs_list = [1.0, 2.0, 3.0]

plt.figure(figsize=(9, 6))

for V_gs in V_gs_list:
    I_d_list = []
    if V_gs < V_th:
        I_d_list = np.zeros_like(V_ds_vals)
    else:
        V_dsat = V_gs - V_th
        for V_ds in V_ds_vals:
            if V_ds < V_dsat:
                # Triode region
                I_d = Kn * ((V_gs - V_th) * V_ds - 0.5 * (V_ds**2))
            else:
                # Ideal Saturation region (flat line)
                I_d = 0.5 * Kn * ((V_gs - V_th)**2)
            I_d_list.append(I_d * 1e3) # mA

    plt.plot(V_ds_vals, I_d_list, linewidth=2, label=f'$V_{{GS}}$ = {V_gs} V')

plt.title('MOSFET $I_D - V_{DS}$ Characteristics (SPICE Level 1)', fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Drain-to-Source Voltage, $V_{DS}$ (V)', fontsize=12)
plt.ylabel('Drain Current, $I_D$ (mA)', fontsize=12)
plt.legend(title='Gate-Source Voltage', loc='upper left')
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
plt.savefig('mosfet_level1_id_vds.png', dpi=350)
plt.show()