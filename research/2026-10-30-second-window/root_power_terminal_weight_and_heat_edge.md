# Uniform power-weight conversion isolates the future spatial heat edge

Date: 2026-10-30. Author: `/root`.
Status: complete auxiliary identities; independent audit requested.
This pays the change of terminal weights in a relative-power endpoint
calculation. The remaining common-Gaussian observation loss is retained
with its exact sign. No rectangle or unrestricted estimate is inferred.

Use NAC/RAC's reduced non-A clock and keep that clock as an explicit
conditioning label. All inequalities below hold for each admitted clock,
or after averaging over that SAME label. They do not replace an average
of conditional relative powers by an unconditional power in the wrong
direction. Fix 1<p<=2 and 0<h<=1.

## PWH1. Comparing terminal and physical weights under any common observation

At a physical time s, let the physical weights be

    G_s=2-W_s,       Z_s=Z_h(s).

Their fixed-terminal Doob projections for terminal t>=s are

    G_s^t=2-gamma W_s,
    B_s^t=eta Z_s+R_s^t,
    gamma=exp(-lambda_A(t-s)/2),   eta=exp(-(t-s)/h),
    0<=R_s^t<=a_max(1-eta).                            (PWH1)

Let mu be the unweighted conditional state measure at s, and apply
ANY one common probability observation to all its weighted measures.
Write m,n for the observed physical G_s,Z_s populations and m_t,n_t
for the corresponding fixed-terminal populations. Positivity gives

    mu<=m<=2mu,       0<=h n<=mu,
    m<=m_t<=m+(1-gamma)mu<=(2-gamma)m,
    n_t=eta n+b,       0<=b<=a_max(1-eta)mu.             (PWH2)

The common conditional A compensator implies

    mass(n)<=a_max,    mass(n_t)<=a_max,
    mass(m)<=2.                                       (PWH3)

For nonnegative finite densities define the raw relative power

    F_p(n,m)=integral n^p m^(1-p).

It is homogeneous, jointly convex, and finite for these capped pairs.
There is a constant C depending only on p,a_max,lambda_A and the fixed
time horizon such that

    |F_p(n_t,m_t)-F_p(n,m)|
       <=C h^(1-p)[(1-eta)+(1-gamma)]
       <=C (t-s)h^(-p).                               (PWH4)

In particular this bound is independent of the observation covariance,
of its spatial width, and of the derivatives of any tested density.

Proof: for a fixed denominator m, both n/m and n_t/m are at most
C/h, by PWH2. The mean-value inequality for z^p yields

    |F_p(n_t,m)-F_p(n,m)|
       <=p(C/h)^(p-1) integral |n_t-n|
       <=C h^(1-p)(1-eta).

Here integral |n_t-n|<=(1-eta)mass(n)+mass(b), and PWH2--3 bound
both terms. For the denominator change, set delta=1-gamma. Then
m<=m_t<=(1+delta)m and

    0<=F_p(n_t,m)-F_p(n_t,m_t)
       <=[1-(1+delta)^(1-p)]F_p(n_t,m)
       <=(p-1)delta F_p(n_t,m)
       <=C delta h^(1-p).

The last step uses n_t/m<=C/h and mass(n_t)<=a_max. This proves
PWH4. Neither a lower bound on n/m nor an entropy logarithm is used.

## PWH2. The exact current-coordinate observation difference

Use RAC's physical current-velocity rational factor p_R. Its terminal
Gaussian velocity variance is zero. At a non-atomic physical s<t the
future Gaussian covariance is

    S_s^t=diag(e Id,0)+theta Gram(s,t),
    Gram(s,t)=sum_(s<r<=t,non-A) q_r L_(r-s)L_(r-s)^T,
    L_l=(-l Id,Id)^T.                                 (PWH5)

Here Gram(s,t) is a positive covariance matrix. The common observation is

    K_e*gamma_(theta Gram(s,t)),
    K_e=gamma_e^x times p_R^v.                         (PWH6)

This is exactly a positive additional Gaussian observation of the
fixed physical observation K_e. No change of heavy-tail direction is
made. Every term is conditioned on the same full non-A clock.

Let H_p^e(s) be the relative power of the PHYSICAL weights at s under
K_e. Define the nonnegative heat-observation loss

    L_p^e(s,t)
       =H_p^e(s)-F_p(physical weights at s,
                              K_e*gamma_(theta Gram(s,t)))>=0. (PWH7)

Its sign follows from data processing for the convex homogeneous
function (n,m)->n^p m^(1-p). A direct proof applies Jensen at each
observed point to n/m under the old population's conditional mixture.
This remains valid for singular Gram matrices by positive covariance
approximation.

Write E_p(s,t) for the power of the FIXED-TERMINAL weights under the
future observation PWH6. At the diagonal E_p(t,t)=H_p^e(t). PWH4,
applied to that SAME future observation, proves the exact decomposition
with a controlled remainder

    E_p(t,t)-E_p(s,t)
       =H_p^e(t)-H_p^e(s)+L_p^e(s,t)+Err_p(s,t),
    |Err_p(s,t)|<=C(t-s)h^(-p).                        (PWH8)

Thus changing terminal weights is paid uniformly in e. The positive
future Gaussian heat loss has NOT been paid by that weight estimate.

## PWH3. What terminal-time integration cancels

Fix a physical interval [a,b], and take 0<epsilon<(b-a)/2. Integrate
PWH8 with s=t-epsilon over a+epsilon<=t<=b. The physical-time
entropy difference telescopes exactly:

    integral_(a+epsilon)^b [H_p^e(t)-H_p^e(t-epsilon)]dt
       =integral_(b-epsilon)^b H_p^e(t)dt
                                -integral_a^(a+epsilon)H_p^e(t)dt.

Since 0<=H_p^e(t)<=a_max h^(1-p), its absolute value is at most
2 a_max epsilon h^(1-p). Averaging the fixed conditioning label gives

    (1/epsilon) E integral_(a+epsilon)^b
                       [E_p(t,t)-E_p(t-epsilon,t)]dt
       =(1/epsilon) E integral_(a+epsilon)^b
                                     L_p^e(t-epsilon,t)dt
                                              +O_T(h^(-p)). (PWH9)

The error is uniform in e and epsilon in the stated range. Conditional
expectations and endpoint integrals are finite by the cap. The formula
does not claim that the nonnegative loss divided by epsilon is bounded
as e decreases, or as epsilon decreases with e already removed.

## PWH4. Precise gain and remaining obligation

FPB separately pays the terminal future-remainder relative-power
current by C[1-exp(-epsilon/h)]^p. PWH4 shows that the weight-change
part of an integrated power endpoint costs only C epsilon h^(-p),
with no logarithmic modulus and no spatial derivative norm. Together
these results remove two specific weight obligations in a potential
power rectangle.

PWH9 identifies the remaining observation edge as the ACTUAL loss
L_p^e for the physical law at s and its future-clock Gram matrix.
A bound on this loss or a signed recursion absorbing it must come from
the actual kinetic evolution. Pointwise data processing gives its
nonnegative sign, which is the expensive sign in this upper endpoint
estimate. A generic entropy cap gives only O(h^(1-p))/epsilon after
division, not the required uniform rectangle control. Frozen-prior
PHR/WOR diagnostics still forbid assuming a geometry-only telescope.

No assertion is made that C h^(-p) by itself has the exact strength
required by WPP's chosen normalization; that question belongs to the
complete power-current equation, whose other terms remain to be
assembled. The logarithmic RAC/RDG route has its own explicit
finite-strip-to-physical-diagonal obligation.

Sources: NAC, `clock_reduced_nonbirth_clock_entropy.md`; RAC,
`clock_rational_observation_signed_strip.md`; FPB,
`root_future_birth_power_bracket.md`; and the inherited exact relative
power gate. The unrestricted target is still unresolved.
