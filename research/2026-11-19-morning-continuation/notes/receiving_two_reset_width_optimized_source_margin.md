# Reset width optimization and the polynomial native source gate

Date: 19 November 2026 UTC. Author: `/root/receiving`.
Identifier: **RWO32**, version 1. Status: proved auxiliary refinement;
independent audit requested. The broad second reset was suggested by
`/root` after PRF32; this note keeps its full receiver-rate cost.

This is a companion to PRF32,
`receiving_two_reset_polynomial_spatial_overlap.md`, frozen
`2fe7af6a15423793a9d6baa98e517cdb3e1b04d3`. Its actual finite-interlacing
law, full even channels, time-dependent additive core, residual NDF
estimate, exact conditioning and fixed-chart hypotheses are retained.
The complete source of WFM32, `f43407fab16c3ccc23b3dbecd9362e0802275c02`,
and SHF32, `e2c12a59e6c07b3407c1b06bbd38066a7c866f74`, was read.
The unrestricted target and the actual net-source upper estimate remain
open.

## 1. A second reset of width B

Fix `0<=a<=1`, a small observation horizon T, and set `B=T^(-a)`.
Apply the PRF construction at every `h in [T/2,T]`, keeping its first
channel, `delta=eta h`, `L=C0/delta`, and gate radius `R=4L`.
Replace the second reset density by

    rho_B(u)=B^(-d)rho0(u/B),
    k2=a2 B^d (R+B)^(-d-sigma),
    J2(y,w)=k2 1_(|y|<=R)[rho_B(y+w)+rho_B(y-w)].       (RWO1)

Because `B<=C L`, the even state-independent envelope

    D2(w)=2k2 ||rho_B||_infinity 1_(|w|<=R+B)

is at most `ell nu/8` after a structural choice of a2. It is finite.
Thus the exact same positive core re-splitting and constant proposal
clock construction apply. A positive proposal resets the TRUE velocity
Y to an independent u with density rho_B. The success schedule mass is

    P_* >= c delta^(1+sigma) delta B^d L^(-d-sigma)
        >= c T^(d+2sigma+2-ad).                       (RWO2)

The common first-mark submeasure has the same fixed relative mass a0
and gives Abar the same smooth compact density r, independently of
the reset u and scheduled times. All pre-reset gate and position-error
estimates in PRF14--16 are unchanged: in particular the NDF translation
modulus for the remaining displacement is uniform in the possibly large
new starting velocity u.

## 2. The common reference keeps the large free flight

Write the postreset displacement as

    D_i=u(h-s2)+N_i,
    E[|N_i|^beta | s2,u]<=C h^(beta kappa),
    kappa=1+1/sigma.                                  (RWO3)

The estimate is uniform in u and follows from the centered residual
maximal estimate. Do NOT treat `u(h-s2)` as an error. Instead compare
both rows with the SAME probability density

    r_(h,T)(z)=E_(s2,u)[r(z-u(h-s2))].                 (RWO4)

Its support is in a fixed compact, because `hB<=1`; its C1 bound is
uniform, because it is a mixture of translations of r. The reference
is common because the scheduled s2 and reset u have exactly the same
laws for both source rows. The analytic first-mark extraction makes
Abar independent of both of them.

Conditional on s2,u, the position-free future row makes N_i independent
of Abar. Smooth translation of r and RWO3 therefore give

    TV(Law(Abar+D_i),r_(h,T)(z)dz)<=C h^(beta kappa).  (RWO5)

The comparison of the TRUE pre-reset position error with Abar still
uses PRF16's NDF smoothing, with error `C eta^(kappa zeta)`, and does
not require any regularity of the row in its velocity state. Select
eta small and then T small, as in PRF. The actual two successful
cohorts have a common spatial component of mass at least c P_*.

Within these cohorts,

    P(|Y_h|>3B)<=C h B^(-sigma),
    P(|A_h|>C0')<=C(delta^(beta kappa)+h^(beta kappa)) (RWO6)

for a fixed large C0'. Both are relative cohort probabilities. The
second bound uses the fixed support of RWO4, so the large free flight
has already been included. Removing these relative losses leaves the
same positive fraction of P_* supported on `|A_h|<=C0'`, `|Y_h|<=3B`.

On the original fixed forecast chart this implies `|V_h|<=C B` and
`|X_h|<=C`, with one fixed C. Hence the conservative, time-retaining
ORIGINAL-position measures restricted to `|V|<=C B` have a common part
of mass at least

    m_B(T)>=c T^(d+2sigma+3-ad).                     (RWO7)

This uses the cutoff only inside the actual rare cohorts. It does not
subtract a whole-law velocity-tail probability from their small mass.
Measurability in observation time follows from the original spatial
density with a terminal-velocity measure furnished by NDF/WFM.

## 3. Full receiving cost and optimized exponent

For senders with `|v|<=CB`, take one receiving ball `|u|<=C'B`, with
C' fixed positive. The actual full lower row gives

    q(t,Y,u-v)|u-v|^(-d-sigma) >= c B^(-d-sigma),
    volume(B_(C'B))>=c B^d.                          (RWO8)

The diagonal point u=v is immaterial. As in SHF/WFM, the bad receiver
set is separated from the sender before the honest first-height stop.
Since the two original hinges are complementary, the sum of the two
bad-receiver volumes is at least the full receiving ball volume. The
same first-bad-jump compensator, including its actual exit jump, gives

    |sigma_(0,alive)^B wedge sigma_(1,alive)^B|
                <= C B^sigma p_h(T).                (RWO9)

The conservative-to-alive loss is at most `T[p_h(T)+p_B(T)]`. Combine
this with RWO7 and RWO9:

    (C B^sigma+T)p_h(T)>=m_B(T)-T p_B(T).            (RWO10)

The stopped source identity retains
`D(T)+e_reg(T)>=eta_h p_h(T)-beta_j-s_jT`. Consequently

    D(T)+e_reg(T)+beta_j+s_jT+C T^(1+a sigma)p_B(T)
       >= c T^P(a),
    P(a)=d+2sigma+3-a(d-sigma).                     (RWO11)

The constants are uniform in the two actual forecast rows and in the
inner cutoff. For each fixed T, the receiving ball is finite; the
native growing source box must contain it before passing the inner
approximation limit. All box terms remain explicitly in RWO11.

Choose a=1 when d>sigma and a=0 when d<=sigma. This gives the sufficient
polynomial communication/source scale

    P_opt=3+2sigma+min(d,sigma).                      (RWO12)

For d>sigma the exponent is `3+3sigma`; for d<=sigma it is the bounded
second-reset exponent `d+2sigma+3`. This is a sufficient lower scale,
not a sharp asymptotic or an upper bound on the actual common mass.

The still-open native task can now be stated as an upper bound
`D_(alpha,j)(T)<=omega(T)T^P_opt+e_(alpha,j)(T)`, `omega(T)->0`, on the
SAME maximal-horizon causal feedback laws, with all errors in RWO11
tending to zero in the established j-first native order at fixed T.
No estimate of this kind has been proved by the reset construction.
In particular the full original source and its hidden-velocity
conditional cancellation remain the mathematical obstruction.
