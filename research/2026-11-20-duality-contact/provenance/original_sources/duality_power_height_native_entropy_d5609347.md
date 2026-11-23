# Power heights and a separately chosen overlap entropy

Date: 20 November 2026. Author: `/root/duality_bridge`.

Status: written auxiliary identities and a conditional native application.
A new strict local/source parameter regime is identified. The complete
same-clock rectangle and its strict coarse-face comparison remain open.
The pointwise identities below have been self-checked; an independent
version-specific audit is requested.

## 1. Sources and the distinction from the previous bridge

The following complete source versions were read:

- current-target rectangle: `challenge_current_target_positive_rectangle_source_matching.md`,
  Git blob `e0760d554a5a740c958cd6a54bbcff8a82896431`;
- nonlinear current frame: `duality_nonlinear_current_target_frame_capacity.md`,
  `78bc79df5242b181c9a7e40f82e1e0dfdca98abe`;
- square-root endpoint bridge: `duality_square_root_endpoint_birth_and_literal_sender_source.md`,
  `e9dc71a33a7e8d0e469b9fce080e7cac1088e179`;
- exponential mirror classifier: `mollification_mirror_clock_exponential_feature_risk.md`,
  `31c4716bdcd5fa6fab244a338ba2447c36b1d9fd`;
- ZDH32: `research/2026-11-19-morning-continuation/notes/native_zero_birth_drift_preserving_exponential_history.md`,
  `5fcd0ff1ad0dec78abb7b96852d4e9f9d7622c78`, and its complete written
  audit `f0bdedf6d0fd5249df991880470d19b92fd414cc`.

The new feature is a power of the ACTUAL height, and its bridge is the
conditional arithmetic mean of that height. It is not the square of the
conditional expectation of the square root of an endpoint feature.

Write

    F_p(u)=u^(-p),  u>0,  p>0,
    E_k(a0,a1)=(a0^(-k)+a1^(-k))^(-1/k),  k>0.       (PH1)

At a zero component, E_k is its continuous value zero. At positive
components its first variations are

    T_i=(E_k/a_i)^(k+1),   0<T_i<=1,
    sum_i a_i T_i=E_k.                                (PH2)

The parameters p and k are INDEPENDENT. The useful regime is

    p>1,   0<k<1/p,   delta=(1-p k)/(p+1)>0.           (PH3)

For example p=2, k=1/4 gives delta=1/6. Constants depending on these fixed
choices are structural in a future application, but that application
still has to choose every other parameter and verify all source laws.

## 2. Exact scalar source inequality

For u,u'>0 put

    D_p(u',u)=F_p(u')-F_p(u)-F_p'(u)(u'-u)>=0.

For any T,T'>0,

    F_p(u')(T'-T)+T D_p(u',u)
      >=(p+1)F_p(u) T^(p/(p+1))
                           [T'^(1/(p+1))-T^(1/(p+1))]. (PH4)

Proof: set r=u'/u. The left side divided by F_p(u) is
`r^(-p)T'-(p+1)T+p r T`. Its minimum over all r>0 occurs at
`r=(T'/T)^(1/(p+1))` and equals the right side. Restricting u or u'
to the native range u,u'>=1 only improves this lower bound. Endpoints
of T,T' follow by nonnegative limits whenever the corresponding term
is finite.

No comparison between source-receiver kernels is used in PH4. It is a
single original transition identity, with its original receiver u'.

## 3. An exact finite-jump reserve for common source rows

Let a_i(z)>0 be two densities at an original phase point z. Define
E=E_k(a_0,a_1) and T_i as in PH2. For a second point z', put

    R_i=(E(z)/a_i(z))^k,  S_i=(E(z')/a_i(z'))^k,
    eta=(k+1)/(k(p+1)).                                 (PH5)

Both R and S are probability vectors. If p k<=1, then eta>=1 and

    sum_i (p+1)a_i(z) T_i(z)^(p/(p+1))
                       [T_i(z')^(1/(p+1))-T_i(z)^(1/(p+1))]
      =(p+1)E(z)[sum_i R_i^(1-eta)S_i^eta-1]>=0.         (PH6)

This equality is direct substitution. The final sign is Jensen for
r->r^eta under the probability R. For eta>1 it is a strict convex
reserve unless R=S. At eta=1 the reserve vanishes identically.

PH6 can be multiplied by any nonnegative ORIGINAL rate K(z,z') and
integrated. The rate must be the SAME for both colours at the same
original source z; source-receiver symmetry is unnecessary. A pair of
independently resampled rows or conditional output rows is not licensed
by this statement. For a SOURCE application, identifying a_i with native
F_p(u_i) requires a common positive carrier mu, so a_i=mu F_p(u_i)
at that source, or else a justified source law for effective heights
that incorporate the unequal carriers. Two arbitrary density-weighted
features with the same K do not by themselves meet that extra source
identification. The finite algebra PH6 is unconditional, but its source
interpretation retains this premise. A Gaussian observation does not
automatically put its latent row mixture into the hypotheses of PH6.

A useful quantitative reserve holds for 1<eta<=2. Let
`H2(R,S)=sum_i(sqrt(S_i)-sqrt(R_i))^2`. Since
`x^eta-1-eta(x-1) >= c_eta (sqrt(x)-1)^2` for x>=0, where

    c_eta=inf_(x>=0,x!=1)
             [x^eta-1-eta(x-1)]/(sqrt(x)-1)^2 >0,        (PH7)

PH6 is at least `(p+1)c_eta E(z) H2(R,S)`. Positivity of c_eta is
rigorous: the quotient extends continuously at 1 with value
`2 eta(eta-1)`, equals eta-1 at zero, and tends to infinity as x tends
to infinity when eta>1. Its infimum is positive by compactness. No
explicit optimal value is asserted. The same proof works for every
fixed eta>1.

## 4. Joint convexity of the fully observed height functional

Let mu_i be finite positive measures on arbitrary latent spaces, with
centres Z_i. Let K be any fixed nonnegative observation channel. For
positive height variables u_i(z), define

    a_i(y)=int K(z,dy) u_i(z)^(-p) dmu_i(z),
    J_K(u)=int E_k(a_0(y),a_1(y)) dy.                   (PH8)

A dominating output measure may replace dy. Assume first positive
finite densities and finite differentiations; truncation and limits
then give the convexity assertion wherever J_K is finite. The channel
may carry every original history label and row. It is held fixed while
varying u, and the SAME channel/prior must be used in the two endpoints.

For a line u_i(t)=u_i+t h_i, let a_i',a_i'' denote its output derivatives.
Cauchy-Schwarz gives

    (a_i')^2/a_i <= [p/(p+1)] a_i''.                   (PH9)

The exact Hessian identity is

    D^2 E_k(a)[b,b]
      =(k+1){(sum_i T_i b_i)^2/E_k
                         -sum_i T_i b_i^2/a_i}.       (PH10)

Consequently

    d^2/dt^2 E_k(a(t))
      >= delta sum_i T_i a_i''
             +(k+1)(sum_i T_i a_i')^2/E_k >=0          (PH11)

if p k<=1. Here delta is as in PH3 (zero is permitted). In the strict
case the first term retains the ACTUAL latent source carrier:

    J_K''(u(t))
      >=delta sum_i int F_p''(u_i(t,z)) h_i(z)^2
                      K^*T_i(t,z) dmu_i(z).           (PH12)

The varying nonlinear posterior T_i(t) is retained. Freezing it at
one endpoint is not asserted. In particular J_K is jointly convex in
both height fields and

    J_K(v)-J_K(u)>=sum_i int F_p'(u_i)(v_i-u_i)
                                           K^*T_i(u) dmu_i. (PH13)

This is a lower entrance bound for the COMPLETE nonlinear functional.
It has no negative Hellinger or root-capacity remainder.

## 5. Actual height bridge and its full source splitting

Fix one genuine current Stein bridge, with original incoming history
and original physical mark q, as in the sources read above. Suppose
its endpoint height u_i,post>=1 is integrable conditionally on that
history and q. Put

    U_i(s)=E[u_i,post | actual Stein information at s],
    m_i=U_i(0)=E[u_i,post | incoming history,q].        (PH14)

Thus U_i is a positive martingale, U_i>=1, and U_i(1)=u_i,post when
that endpoint height is measurable in the endpoint data. If there is
additional endpoint information, it must be retained as a separate
conditional Jensen source, exactly as for endpoint revelation in the
old square-root bridge.

If the actual bridge generator is `(q/2) A_s:D^2` and p_s is its
original density, its population f_i=p_s F_p(U_i) satisfies

    partial_s f_i=(q/2)D_jD_l[(A_s)_(jl)f_i]
                    -div J_i+B_i,
    J_i=q p_s F_p'(U_i) A_s grad U_i,
    B_i=(q/2)p_s F_p''(U_i)|grad U_i|_(A_s)^2>=0.      (PH15)

These are product-chain identities; they introduce no derivative of
A_s. All q labels and the original row are retained. The total interior
birth mass and the literal finite entrance source obey

    int B_i=E F_p(u_i,post)-F_p(m_i),
    E D_p(u_i,post,u_i,sender)
      =int B_i+D_p(m_i,u_i,sender).                    (PH16)

The equality is merely addition and subtraction of F_p(m_i). It says
that the full original transformed-height curvature is counted once.
It does not say that the signed linear drift
`F_p'(u_i,sender)(m_i-u_i,sender)` is an absolutely bounded capacity.
That drift still requires the original physical height equation and
its true Palm compensation.

PH13 applies to the finite entrance in a FIXED Gaussian frame, with
v=m and u=u_sender. The old bridge's concavity debit arose from using
square-root conditional features; it need not be paid for PH14.

## 6. Two Gaussian frames: an exact, source-independent entrance debt

For a Gaussian heat matrix C>0 write J_C. If C'>=C in matrix order,
then J_C'(u)>=J_C(u), because the extra common Gaussian channel and
concavity/homogeneity of E_k give this monotonicity. Combining it with
PH13 yields

    J_C'(m)-J_C'(u)
      >=dJ_C(u)[m-u]-[J_C'(u)-J_C(u)].                (PH17)

Every posterior change is included. The only adverse term in PH17 is
the exact incoming Gaussian heat increment of the OLD native power
features. No total root capacity, no rare-cohort normalization and no
square-root capacity error occur in PH17. Its proof was independently
noticed by the root and this workstream.

PH17 does not make the heat increment free. Its original-mark integral
and its comparison with the SAME actual bridge Fisher and mirror
history still have to be proved. In particular a Gaussian channel
restricted to a rare future event cannot replace the original law.

## 7. Native source and ordered-limit feasibility

The exact ZDH32 source and audit supply, on their declared actual
ODP history and before true source-box exit, nonnegative heights
`H_i,j=F_i,j/alpha` with

    (P+L_actual) H_i,j <= A+eps_j/alpha=:A_j,
    H_0,j+H_1,j>=s_alpha/alpha,
    H_i,j(0,z_i)<=2delta_j/alpha.                       (PH18)

Keep the actual original-drift equality, full receivers, subcritical
growth/localization and j-first limiting order in that source. This
note does not construct a different law, infer its curvature gain, or
assert that an arbitrary nonnegative height satisfies PH18.

Fix tau>0, set u_i=1+tau H_i,j and g_i=u_i^(-p). The exact original
jump chain gives

    (P+L_actual)g_i
      =F_p'(u_i)(P+L_actual)u_i
                    +int D_p(u_i',u_i) K_actual
      >=-c_j g_i+int D_p(u_i',u_i)K_actual,
    c_j=p tau A_j.                                    (PH19)

Indeed `-F_p'(u_i)=p u_i^(-p-1)<=p g_i`. The same pair obeys

    g_0+g_1<=1+(1+tau s_alpha/alpha)^(-p).              (PH20)

For a fixed sum u_0+u_1>=2+tau s_alpha/alpha, convexity of u^-p
maximizes the sum at one endpoint u_i=1. Own-birth masses tend to one
in the fixed-alpha j limit. Thus the exact discounted/weighted source
budget of the old ledger applies with a polynomial separation floor
`O(alpha^p)` and c_j tending to p tau A. The true exit g_i lies in [0,1]
and must be retained before the original exit probability is sent to
zero. This does not supply the missing common-position overlap.

At each finite classical stage the native heights have the inherited
subcritical growth. An individual finite q Gaussian-tilt mark therefore
has integrable endpoint height, so PH14 is legitimate. Small physical
marks use the classical second-order compensated convention, and the
full positive transformed curvature in PH19 can be passed by the
actual stopped source budget. This is not an absolute-value bound on
the unpaired linear height generator. The signed source is passed only
after the true physical/Palm cancellation. A complete source-compatible
rectangle is consequently still a stated obligation.

## 8. Polynomial native classifier with summable mirror history

Retain the exact sharp same-time modulus, finite native scale window,
original bounded current tilts, and normalized mirror carrier M1--M7
in `31c4716bdcd5fa6fab244a338ba2447c36b1d9fd`. Suppose the actual
nonnegative heights satisfy

    H_0 >= w_alpha/alpha-c_floor,
    H_1 >= (1-w_alpha)/alpha-c_floor.                  (PH21)

The native heights in PH18 retain those inherited lower barriers.
Let `g_i=(1+tau H_i)^(-p)`. For z>=2 c_floor/b0, on the bad set
`w_alpha>b0 alpha z` for colour 0 (or its opposite for colour 1),

    g_i <=(1+tau b0 z/2)^(-p).                        (PH22)

The same nearest-low/high-set classifier and mirror noise moment give

    R_k^g(z) <=C Mbar[(1+c tau z)^(-p)+exp(-d z)]       (PH23)

for `z0<=z<=c_f/alpha`, where `R_k^g` is the E_k overlap. To justify
its classification use, E_k(a0,a1)<=min(a0,a1), so it is at most the
risk of every declared binary classifier. No immutable-colour fidelity
floor is needed. The constants retain the fixed original geometry,
noise exponent, tau,p,k, and c_floor.

The function x log(eM/x) is increasing for 0<x<=M, so PH23 and the
same perspective Jensen step as M13 imply

    int_(normalized mirror, original time/birth measure)
           R_k^g log(eM/R_k^g)
      <=C Mbar[(1+tau z)^(-p)log(e+tau z)
                                      +(1+z)exp(-d z)]. (PH24)

The integral over z from z0 to infinity is finite precisely in the
used range p>1 (the displayed upper certificate alone is not integrable
at p<=1). Its exact finite value, with all tau dependence retained,
therefore bounds the full mirror risk-log history uniformly in the
finite logarithmic window. The outside carrier remains C/(b r), and
`|dr|/r=sigma dz`; no inverse-b amplitude factor is removed.

This is a finite-native-window statement. At fixed alpha, two positive
power features have a simultaneous floor; no integral all the way to
r=0 at fixed alpha is asserted. Fix the finite parameters and alpha,
take the classical j limit first, then the native alpha limit, and only
then enlarge the scale window as allowed by the complete source.

## 9. The new compatibility and the remaining obligation

The Brier choice k=1 forces p<1 for the strict source completion in
PH11, whereas the native history certificate PH24 uses p>1. Separating
the overlap exponent k from p removes that elementary conflict: choose
p>1 and k<1/p. PH6 supplies a strict full-jump Rényi reserve before
observation, PH11--13 remove the finite entrance concavity loss in a
fixed observer, and PH19--24 preserve explicit native source and history
scopes.

The still-unproved bridge is quantitative and specific: combine the
height bridge with its SAME actual Gaussian-clock observation, pay the
exact entrance heat increment PH17 relative to the same actual local
Fisher/history, perform the signed physical height-generator cancellation,
and then compare the resulting total history/source/boundary costs with
a certified coarse common component. None of PH1--24 alone proves that
strict comparison or the unrestricted target theorem.
