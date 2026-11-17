# An unkilled Gaussian power fine face from logarithmic width selection

Date: 2026-11-17 UTC. Author: `/root/alternative_route`.
Identifier: **SFF27**, version 1.
Status: complete auxiliary parameter/fine-face theorem; independent
audit requested. No missing interior current is inferred from it.

The parameter selection is due to `/root`. This note verifies it on
the SAME original continued CPB/GSM law, proves the full-phase budget
it uses, and retains the predeclared family and terminal-strip shifts.
It supersedes the need for GGF's ADDITIONAL expanded-gray killing in
this particular fine-face construction. GGF's actual stopped theorem
and exit identities remain valid.

## 1. The original law is continued without a new stop

Fix alpha, then a CPB classical index j, and use the original all-mark
smooth even GSM row q_s. Keep its COMPLETE continuation on a fixed
structural strip. Its original bit I and clipped field
f_j=clip_[0,1] W_j have

    sup_t E|f_j(t,Z_t)-I|<=C alpha+e_j,                     (SFF1)

where e_j tends to zero at fixed alpha and includes the original-box
errors. This is the CPB stopped estimate followed by GSM's already
paid FIXED quarter-gray event of probability O(alpha). Continuing
after that old event changes a bounded error by at most O(alpha).
No new threshold delta_alpha and no new killing measure is introduced.

On the original growing CPB box the SAME field has the sharp
same-time approximation modulus

    |f_j(t,z)-f_j(t,z')|
        <=(1+C alpha)rho_0(z,z')^alpha+2e_j,
    rho_0(z,z')=(|v-v'|^8+|x-x'|^(8/(1+sigma)))^(1/8).      (SFF2)

The full continued path outside that box is counted as an error;
the cutoff field outside it is not assigned this sharp modulus.

The statements below also hold for a prescribed finite original
first-source family, retaining its actual birth S and total-mass
normalization, whenever its SAME-law weighted version of SFF1 holds.
That bound follows by restricting the original nonnegative error to
one genuine first event of multiplicity at most one and retaining the
source's structural positive total mass. A postselection on future
survival or a new product receiver is not used.

## 2. One full-phase Gaussian observation family

Write R=exp(-z). Observe the full current phase with the GSP kinetic
Gaussian at velocity scale R and position scale R^(1+sigma), after
reconstructing (X,V) from the free-transport observation. The fixed
copy amplitude may range in one declared compact positive interval
[theta_0,theta_1]. It may be revealed as an independent observation
parameter; the physical law and original S,I remain unchanged.

All current physical times and birth weights are denoted by a finite
positive measure dOmega, of structural total mass. Let B_z be the
integrated original-bit Brier risk, also integrating the declared
copy-amplitude parameter if present. Density powers and matrix faces
below are integrated over precisely these same weights.

Choose fixed 0<gamma<1 and small b_0>0. For z>=z_0 and alpha z<=c_f,
intersect the two level sets

    {f_j<=b_0 alpha z},       {f_j>=1-b_0 alpha z}

with the ORIGINAL CPB BOX. SFF2 separates them in rho_0 by at least
exp(-gamma z), after the fixed-alpha classical errors are removed.
The probability that the Gaussian noise crosses a quarter of that
distance is at most C exp[-c exp(2(1-gamma)z)]. The nearer-set classifier
therefore fails only when the original field error exceeds b_0 alpha z,
when the original phase lies outside its box, or on that Gaussian tail.

Apply nonnegative layer cake before using SFF1. This proves on the
FULL continued law

    int_(z_0)^M B_z dz<=C,
                  z_0<=M<=c_f/alpha,                         (SFF3)
    B_z<=C/z+C exp[-c exp(2(1-gamma)z)].                     (SFF4)

The first is the full-phase version of the inherited PFF/BGR mechanism.
No raw-position decoder of a different natural law is substituted.
At finite j there are additional terms tending to zero at fixed
alpha, uniformly on each declared finite positive-floor family. The
box contribution times M is also removed in this order, since
M<=c_f/alpha. There is no interchange of alpha and j here.

## 3. Terminal-strip translation does not change the prior

For a fine terminal face with r_z=R^sigma, physical time is s=T-r_z.
Take terminal T in a fixed strip J=[T_0,T_1], and choose the original
birth strip with a fixed buffer so S<T_0-r_max for every admitted r_z.
Under the exact change of variables T=s+r_z,

    int_J B_z(T-r_z,T)dT
           =int_(J-r_z) B_z(s,s+r_z)ds.                     (SFF5)

All shifted strips lie in one fixed slightly enlarged physical strip.
Their indicators are bounded by its indicator. Original birth weights
M(dS) remain untouched. If a declared deterministic time weight is
present, retain its shifted value and use its common structural upper
bound, or its prescribed finite dominating dOmega, in SFF1--4.

Thus SFF3 applies to the actual fine terminal faces even though their
physical times translate with z. The same state and field are evaluated
at s; no terminal-time law is identified with a different physical-time
law. The pre-reward/elapsed-time buffers are imposed before this step.

## 4. A logarithmic-width family with a small normalized matrix face

Let L=log(1/alpha) and choose the deterministic interval

    Z_min=L^2,       Z_max=alpha^(-1/2),
    ell_alpha=log(Z_max/Z_min).                            (SFF6)

For sufficiently small alpha it lies inside [z_0,c_f/alpha], and
ell_alpha tends to infinity. Use the LOG-UNIFORM probability measure

    dPi_alpha(z)=dz/[z ell_alpha],
                    Z_min<=z<=Z_max.                       (SFF7)

The entire family is declared at fixed alpha before removing j and
individual errors. Equation SFF3 yields

    E_(Pi_alpha)[z B_z]
        =(1/ell_alpha)int_(Z_min)^(Z_max) B_z dz
        <=C/ell_alpha ->0.                                (SFF8)

Set

    eta_alpha=ell_alpha^(-1/2),
    epsilon_z=p_z-1=eta_alpha/z.                           (SFF9)

Then p_z is uniformly in (1,2) for small alpha, and

    epsilon_z z=eta_alpha ->0.                             (SFF10)

The stronger small product in SFF10 is deliberate. Taking merely
epsilon_z=1/z would also make the fine faces vanish, but would leave
epsilon_z z equal to one.

Let P_i be the Gaussian observed densities at one declared parameter,
P=P_0+P_1, u=P_1/P, U=u(1-u). For any actual bounded matrix label
|A_lat|<=M_*, let A_i=E[A_lat|observation,I=i]. Use the BPF objects

    R_p=int[P^p-P_0^p-P_1^p],
    Q_p=Phi_p+M_*^2 R_p,
    0<=Q_p<=4M_*^2 int P^p U+M_*^2 R_p.                   (SFF11)

These quantities use the SAME prior and original bit at every point.
The label may be a normalized small-mark matrix varying with R; only
its declared uniform bound enters the fine estimate.

The full kinetic Gaussian density supremum satisfies

    ||P||_infinity<=C exp(Q z),       Q=d(2+sigma).          (SFF12)

Consequently, uniformly in the whole predeclared family,

    ||P||_infinity^(epsilon_z)
        <=exp[Q eta_alpha+eta_alpha log C/z]=1+o(1).        (SFF13)

The bounded-amplitude condition is retained in C. If the copy amplitude
is also varied with alpha, SFF13 additionally requires its logarithmic
normalization times max epsilon_z to tend to zero; no such variation
is assumed here.

The BPF binary entropy estimate, applied homogeneously and then with
concavity over the finite dOmega measure, gives

    R_(p_z)/epsilon_z <=C B_z log(eC/B_z),
    Q_(p_z)/epsilon_z
       <=C[(z/eta_alpha)B_z+B_z log(eC/B_z)].               (SFF14)

The fixed total mass only changes C. Since SFF4 gives B_z<=C/z on
this range, the entropy term is uniformly
O(log Z_min/Z_min). Averaging SFF14 and using SFF8 proves

    E_(Pi_alpha)[R_(p_z)/epsilon_z] ->0,
    E_(Pi_alpha)[Q_(p_z)/epsilon_z]
       <=C ell_alpha^(-1/2)+C log Z_min/Z_min ->0.          (SFF15)

This is an UNSCALED bounded-matrix fine face, already divided by its
coarse density-polarization scale epsilon_z. Its Gaussian density
inflation tends to one, rather than merely staying bounded. The older
BPF fixed raw-floor optimization does not apply to this selected
family.

## 5. Coarse normalization, selection, and order of limits

At a fixed positive coarse Gaussian covariance, structural positive
masses of both original colors and uniform compact tightness give

    R_(p_z)^coarse/epsilon_z>=c>0                       (SFF16)

uniformly for small epsilon_z. One direct proof restricts both color
measures to a common compact core, uses positive Gaussian likelihoods
on one bounded observation ball, and uses the uniform convergence
[1-u^(1+epsilon)-(1-u)^(1+epsilon)]/epsilon ->h(u)
on a compact posterior subinterval. This coarse face concerns the
same original cohort; it does not presume a product receiver after
an undisclosed selection.

For the averaged formulation, normalize EVERY member's faces and
current by its own epsilon_z before integrating dPi_alpha. Then
SFF16 keeps a uniform positive coarse face while SFF15 makes the
matrix and density fine faces vanish. This is a deterministic
parameter integral, not a mixture of physical priors or a refit of I.

Alternatively, because all displayed fine costs are nonnegative,
there is a deterministic z_alpha in the predeclared interval with
no larger normalized total fine cost than its average. The entire
(z,p_z) family and its minimum positive width have already been fixed
at alpha before the individual classical errors are removed. It is
not legitimate to choose an arbitrary new zero-copy floor after a
nonuniform j-limit. Keeping the averaged family avoids that issue.

If a separately verified same-field transfer costs D_alpha/epsilon_z,
its worst normalized cost here is at most

    Z_max D_alpha/eta_alpha.                               (SFF17)

In particular D_alpha=O(alpha log(e/alpha)) makes SFF17 tend to zero.
The actual rate of any proposed transfer must be inserted; SFF17
does not assert a transfer merely because the fine bit risk is small.

## 6. Exact gain and obligations that remain

SFF15 removes the unscaled matrix fine-face penalty without adding a
new gray-killing current. It also provides epsilon_z log(1/R_z)->0,
which can be used wherever a genuinely verified current contains
that product. It does not make a one-sided absolute estimate into a
binary signed estimate, prove a covariance-order telescope for changing
labels, or pay an unverified interior density-score term.

Every fixed-parameter physical/current identity, source weight, and
extra kinetic covariance direction still has to be checked before
averaging it over this family. The problem's exact target remains open.

## Sources and credit

- CPB v2, `../../2026-11-09-signed-current/notes/classical_prelimit_common_folded_transport_bridge.md`,
  `9c264371414cff9e6206dfe9c9abb6c36147c00d`.
- GSM v2, `../../2026-11-13-continuation/notes/gray_band_exit_and_all_mark_smooth_baseline.md`,
  `56bc611c05c4d75045a0b37a1f0ff2e354fced1a`.
- BGR27 v2, `alternative_binary_gaussian_remainder_and_moving_label_budget.md`,
  `bd492bf2be595774ac9e6634a668012f8a67462c`: same-law full-phase
  layer cake and the source-scope correction.
- BPF, `../../2026-11-09-signed-current/notes/binary_polarization_matrix_potential_fine_face_gate.md`,
  `36bbd00ea2d52419a69c013eb4575ab9efbee323`.
- PFF26, `../../2026-11-16-evening-continuation/notes/fourier_raw_position_fine_window_and_coarse_face_obligation.md`,
  `de00abb3341dcbd4479ec8f2f1173e73bf87e4e5`: inherited level-set
  and layer-cake mechanism, with its own raw-position hypotheses kept
  separate from the original phase law used here.

The logarithmic z-selection, epsilon=eta/z refinement and no-new-killing
proposal are due to `/root`. The full-phase law audit, quantitative
averaged estimate and terminal-strip reconciliation were supplied here.
