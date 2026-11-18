# Positive finite mark channels with a paid entropy-weighted source

Date: 2026-11-18 UTC. Author: /root.
Identifier: **PCE28**, version 1.
Status: exact consequence and refinement of EWR28; independent audit requested.
The signed finite-factor binary current is still unproved.

EWR's logarithmic gradient estimate also pays a simpler cell-average
approximation. Unlike the Jackson harmonic representation or the moment
correction, this dictionary consists of nonnegative scalar jump channels.
This additional property does not supply a coefficient-potential sign.

## 1. Exact same-law setting

Use EWR28 v2, blob `387989a2fc5d9c5fca1d5302bcd87f450345bf3a`:
the actual original-color measures mu_i, the common FRA stable smoother
K_h, h0<=h<=1, kappa_h=h^(-1/sigma), Z=1+log(1/h0), and the fixed
monotone CSP test Htilde with beta_i>=0. Its declared density exponent
satisfies delta log M_den<=C0. Its exact Euler relation gives

    0<=sum_i beta_i P_i<=Htilde<=C(P0+P1).

The actual row satisfies lambda<=q<=Lambda and is increment-even.
The actual process is never replaced by the approximating channels.

Fix B>=2, 0<epsilon<=1/8, 0<tau<=1/8 and

    r_min=tau^(1/(2-sigma))/kappa_max,
    kappa_max=h0^(-1/sigma).

Make one fixed dyadic radial-shell family from r_min to 4B. Within
each shell, use a symmetric radial/angular partition with relative
diameter epsilon as in OGQ: every cell E_j has finite positive stable
mass and a representative w_j such that

    min(|w-w_j|,|w+w_j|)<=epsilon |w|, w in E_j.

Each cell stays within one dyadic shell. The number N_cell obeys

    N_cell<=C epsilon^(-d)[Z+log B+log(1/tau)].       (PCE1)

The cells and all their coefficients are selected once for the whole
declared h interval. Define the exact stable-measure cell means

    q_j(t,zeta)=nu(E_j)^(-1)int_(E_j)q(t,zeta,w)nu(dw).

They lie in [lambda,Lambda]. At a given h activate all cells in a
WHOLE dyadic shell whose inner radius a satisfies kappa_h a<=B.
Define

    qhat_h=lambda+sum_(j active) [q_j-lambda]1_(E_j). (PCE2)

Thus qhat_h has the original ellipticity bounds and the exact evenness.
It is a constant full stable baseline plus finitely many NONNEGATIVE
finite-activity scalar channels. Each excess coefficient q_j-lambda
belongs to [0,Lambda-lambda]. This claim concerns the multiplier
decomposition, not a new actual-law construction.

The fixed sender vector and h-masked mark features can be taken as

    b=(lambda,q_1-lambda,...,q_N-lambda),
    c_h(w)=(1,1_(E_1 active),...,1_(E_N active)).

At most one cell is active at any mark, so

    ||c_h(w)||<=sqrt(2),
    R_H^2<=2[lambda^2+N_cell(Lambda-lambda)^2].       (PCE3)

Only c_h changes with h. The posterior vector K_h*(b mu) has the
same fixed latent b in its auxiliary derivative.

## 2. The weighted first-difference estimate

EWR3 proves, for the ACTUAL beta_i held fixed,

    sum_i int mu_i int beta_i |D_w K_h(y-Zeta-Lw)|dy
       <=C kappa_h[1+kappa_h^2 |w|^2],

with the analogous second-derivative bound
C kappa_h^2[1+kappa_h^2 |w|^2]. Here Zeta means the physical latent
coordinate; it is unrelated to the log width Z.

For J_w K=[K(.+Lw)+K(.-Lw)-2K]/2, its first mark derivative vanishes
at w=0. Combining the first-derivative bound with integration of the
second derivative from zero gives

    weighted |D_w J_w K_h|
       <=C kappa_h min(kappa_h|w|,1)
                              [1+kappa_h^2|w|^2].   (PCE4)

Along a relative-cell segment, the scaled mark length stays within
structural multiples of u=kappa_h|w|. Evenness handles the representative
with opposite orientation. Therefore

    sum_i int mu_i int beta_i |J_w K_h-J_(w_j) K_h|dy
       <=C epsilon min(u^2,u)(1+u^2).               (PCE5)

This is an integrated colored/output estimate. No pointwise bound
on a sender's likelihood ratio is used. The exact cell cancellation
int_(E_j)(q-q_j)nu=0 holds for each sender before averaging, so PCE5
is a valid estimate for the literal rough-row residual.

On all active shells u<=C B. Integrating PCE5 against the complete
stable radial measure over that range gives

    |source_active|
       <=C epsilon kappa_h^sigma
           int_0^(C B) min(u^2,u)(1+u^2)u^(-1-sigma)du
       <=C epsilon kappa_h^sigma B^(3-sigma).        (PCE6)

For u<=1 use u^(1-sigma), which is integrable because sigma<2.
For u>=1 the largest power is u^(2-sigma), whose integral is
O(B^(3-sigma)). The possible smaller-power logarithm at sigma=1
is bounded by the same displayed power. No omitted far tail is
hidden in PCE6; it is the active part only.

## 3. Core, true outer tail and complete source payment

The paired small core is exactly as in EWR:

    |source_core|<=C tau kappa_h^sigma.

Outside the active shells, apart from that core, qhat_h=lambda and
q-lambda>=0. Both true receiving terms are nonnegative against beta_i.
The literal sender loss and the exact Euler inequality give

    source_tail>=-C kappa_h^sigma B^(-sigma) E,
    E=int Htilde.

Thus the complete same-law source satisfies

    sum_i int beta_i e_i
       >=-C kappa_h^sigma [tau+epsilon B^(3-sigma)]
                            -C kappa_h^sigma B^(-sigma)E. (PCE7)

The original paired PV and all true tails remain. At fixed delta and h0
the global finite beta bound ensures actual source integrability, while
the weighted estimates, rather than that crude bound, give the uniform
constants in PCE7.

On a fixed physical strip of length T, integration over h0<=h<=1 gives
the total adverse source certificate

    C_T Z [tau+epsilon B^(3-sigma)+B^(-sigma)].       (PCE8)

Choose, for example,

    B=Z^b, b>1/sigma,
    epsilon=Z^(-a), a>1+b(3-sigma),
    tau=Z^(-s0), s0>1.

Then PCE8 tends to zero and

    N_cell<=C Z^(1+ad),
    R_H^2<=C Z^(1+ad).

The safe PEA exponent delta=c Z^[-(1+ad)(1+1/sigma)] is compatible
with delta log M_den tending to zero. No division by delta appears in
PCE8. This works for every d>=1 and 0<sigma<2.

## 4. Scope of the added positivity

PCE supplies an exact positive finite-channel multiplier dictionary,
fixed latent labels, polynomial factor cost and the fully paid binary
source. It does NOT assert that channel posterior potentials are
monotone, curl-free, positive under polarization, or sufficient to
pay the physical current. FND, CSE and PSO retain their stated
obstructions to such shortcuts. In particular the tail argument is
a LOWER binary-current bound, not an unpolarized UPPER power bound.

The next use-point is a signed spatially integrated coefficient
identity for these positive scalar channels, with every actual
physical and auxiliary face retained.

Sources: EWR28 v2 `387989a2fc5d9c5fca1d5302bcd87f450345bf3a`,
OGQ28 v2 `145d6b46de510e0bc0c8dd5dad341936d9149aab`,
CSP28 v2 `63c7990674ab58bf8a66cecf64aeb09c3c618a56`, and
RQP28 v1 `62246ec1d8e1772094cf98426f5eef508fa34f3b`.

Fixed research deadline: 2026-11-18 04:39:15 UTC.
