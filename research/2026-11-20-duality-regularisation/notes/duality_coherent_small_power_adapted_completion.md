# Coherent small-power heights under adapted Gaussian completion

Date: 20 November 2026. Author: `/root/duality_bridge`.
Identifier: **CAG34**, version 2.
Status: a fixed-interval, source-relative observation stability estimate
and a compatible native coarse diagonal. The reset covariance is still
unpaid; this is not a target proof.

The exact sources read for this calculation are AGC34 version 2,
`mollification_adapted_gaussian_completion_and_reset.md`, blob
**3fd2b49cfab2c41890221c7e8453b9ba2663cdc8**; the actual semimartingale
height lemma M1--M15, blob
**9bfb5918afe47d56e99dd4c26581d91708f5ecf4**; and SDH34, blob
**d2c569d5d0622621d0c4516cbcb1de83b7d81be5**. The new reason to revisit
a coherent future target is SDH's variable-power diagonal. The old
fixed-power rare-clock height penalty is not uniform as the power tends
to zero, while the complete martingale convex birth now tends to zero.

## 1. A single coherent terminal variable on the actual law

Fix a genuine finite classical original law, one physical interval
`[t0,T]`, a common probability carrier, and its entrance cohort label I
in `{0,1}`. Keep the original full receiving values and the complete
crossing mark at an honest source stop. On a stopped path the two
terminal heights below are evaluated at the SAME stopped physical point
and time. The stopped forecast is continued constantly, as in AGC.

Let H_i^end be those nonnegative terminal heights. Assume the actual
native estimates

    H_0^end+H_1^end >= S_alpha,
    E H_I^end <= m0+A(T-t0)+o_j(1)=:m_j.              (CAG1)

For the literal zero-birth family m0=0 and
`S_alpha=s_alpha/alpha`, with a structural positive lower bound on
s_alpha. The first inequality is pathwise; the second is ANNEALED over
the genuine original law and its clock. It is not made conditional on
a rare future-clock event. Stop/remove errors are dealt with in the
usual j-first order at each fixed alpha, cap and interval.

For p>0, tau>0 and the actual concave cap rho_M(h)=Mh/(M+h), put

    u_i^end=1+tau rho_M(H_i^end),
    U_i(s)=E[u_i^end | actual completed past at s,
                         permitted full exogenous clock],
    F(u)=u^(-p).                                      (CAG2)

The height target is fixed for this entire interval. It is not reset
at each physical time. Every past and auxiliary-germ variable used in
this conditional expectation stays LATENT. The observation below
reveals at most the permitted original clock and its single Gaussian
output; it does not also reveal the entrance point, cohort, bracket,
independent Gaussian sample, or an earlier Gaussian output.

Conditional on the clock and entrance data, include the possible initial
germ as a zero-duration disclosure from the scalar conditional mean to
the actual initial projection, exactly as M2a. No trivial-germ or Markov
assumption is required. The arithmetic martingales are bounded between
1 and `1+tau M`.

Subadditivity of rho_M and conditional expectation give, for every s,

    U_0(s)+U_1(s) >= K_alpha,M:=2+tau rho_M(S_alpha).

As F is decreasing and convex, the maximum of F(u)+F(v) subject to
u,v>=1 and u+v>=K is attained at (1,K-1) or its swap. Consequently

    F(U_0(s))+F(U_1(s)) <=1+(K_alpha,M-1)^(-p).        (CAG3)

## 2. The complete unweighted coherent birth tends to zero

Let B_i be the complete convex curvature measure of F(U_i), including
the initial germ, continuous orthogonal bracket and every revelation
jump. Its expectation is the exact endpoint Jensen difference. Write

    mathsf B_i=E B_i(total),    mathsf B=sum_i mathsf B_i.

The initial own-feature integral is at least
`(1+tau m_j)^(-p)`: first retain the actual scalar conditional own
height, then use Jensen after averaging all clocks and entrance data.
The terminal feature sum is bounded by CAG3. Hence

    0<=mathsf B
      <=1+(K_alpha,M-1)^(-p)-(1+tau m_j)^(-p)
      <=p log(1+tau m_j)+(K_alpha,M-1)^(-p).          (CAG4)

There is no sum of per-mark capacities here. This is the birth of ONE
coherent bounded terminal variable on the whole actual interval.
The estimate uses one common carrier for both height fields. Two
unrelated carriers with two own-height bounds do not establish CAG3
or CAG4.

For SDH's diagonal

    L_alpha=log(1/alpha),
    p_alpha=L_alpha^(-beta),  1/2<beta<1,
    M_alpha=alpha^(-K),      K>1,

and fixed tau,T,A, taking j first gives

    mathsf B <= C p_alpha+exp[-p_alpha(L_alpha+O(1))]
                       ->0.                         (CAG5)

This statement keeps the ACTUAL finite cap at each alpha. It does not
pass through a fixed cap with a falsely vanishing floor.

For the literal native family one can sharpen CAG4 by retaining the
opposite initial height as well. ZBU32, exact blob
**13364903477669cc33c67f721b252a011b191c57**, has own birth height zero
and opposite birth height exactly 1/alpha: its smoothed radial cost
equals one at both radius zero and the unit anchor distance. Both
heights satisfy the same actual drift upper bound, so

    E H_I^end<=AT,
    E H_(1-I)^end<=1/alpha+AT                         (CAG5a)

after the classical limit, with the same honest terminal stop. Jensen
applied separately to these two tagged conditional initial means gives
the initial coherent feature sum lower bound

    [1+tau rho_M(AT)]^(-p)
          +[1+tau rho_M(1/alpha+AT)]^(-p).

The terminal upper bound CAG3 uses
`S_alpha=(2exp(-c0 alpha)-1)/alpha`, which differs from 1/alpha by
at most 2c0. Since rho_M is 1-Lipschitz and its value there is
comparable to 1/alpha when M>>1/alpha, the mean value theorem yields

    mathsf B<=p tau AT+C_(tau,c0) p alpha^(p+1)(1+AT).
                                                               (CAG5b)

Thus the native complete coherent birth is O(p), without the earlier
cap/native floor. This uses BOTH genuine height mean bounds on the
same original law. It is not available from the weaker own-only
abstract hypothesis CAG1 alone. In particular CAG9 below becomes O(p)
for a fixed c, and remains small under any fixed cap-test factor
`U^(C_*p)` on VSB's slower diagonal with `c_diag C_* K<1`.

## 3. Adapted completion has a deterministic logarithmic current budget

Conditional on the original exogenous clock and entrance centre, let
M_s be the n-dimensional actual continuous forecast martingale and
let `B_s^M=<M>_s`. Suppose

    0<=B_s^M<=Lambda Gamma,
    C0=(Lambda+c)Gamma,
    Sigma_s=C0-B_s^M,         c>0, Gamma>0.           (CAG6)

All matrices here are ACTUAL Gaussian covariances. In the kinetic
application n=2d and Gamma is the original complete interval Gramian;
the actual Stein matrices, not a rescaled replacement clock, enter B^M.
AGC proves that the random kernel

    K_s(y)=gamma_(Sigma_s)(y-M_s)

satisfies `dK_s=-grad_y K_s dot dM_s` and has a fixed uncoloured
Gaussian mean. Its covariance trace budget is exactly

    int tr(Sigma_s^(-1)dB_s^M)
       =log det C0-log det Sigma_end
       <= n log((Lambda+c)/c)=:L_c.                  (CAG7)

The equality follows from the finite-variation log-determinant chain,
not from commuting the bracket matrices. The final bound is pathwise
and independent of the clock magnitude and of Gamma's condition number.

Set `n_i(s,y)=E[F(U_i(s)) K_s(y)]`, with clock retained as a common
output tag if it is being conditioned on. The exact observed measure
equation is AGC A8:

    dn_i=-E[F'(U_i)d<U_i,M> dot grad K_s]
                                      +E[K_s dB_i]. (CAG8)

This equation includes all positive singular birth and initial-germ
atoms. The current involves only the continuous cross bracket because
M is continuous. It is not legitimate to replace the full U_i by a
pointwise spatial gradient.

Let a positive measure dominate the continuous brackets and write
`v_i=d<U_i^c>/dell`, `A=dB^M/dell`,
`h_i=d<U_i,M>/dell`. The positive block bracket matrix implies

    h_i^T Sigma^(-1) h_i <=v_i tr(Sigma^(-1)A).

For an actual Gaussian density,

    int |h dot grad gamma_Sigma|dy
          =sqrt(2/pi) sqrt(h^T Sigma^(-1)h).

Since `(F')^2/F''=[p/(p+1)]F<=p/(p+1)` and
`dB_i^cont=(1/2)F''(U_i)d<U_i^c>`, Cauchy--Schwarz on the original
path and bracket measure, followed by CAG7, gives

    total L1 current_i
      <=(2/sqrt(pi)) sqrt([p/(p+1)] L_c mathsf B_i).

The positive source has L1 mass exactly mathsf B_i. Thus

    ||n_i(end)-n_i(start)||_1
      <=mathsf B_i+(2/sqrt(pi))
                    sqrt([p/(p+1)] L_c mathsf B_i),
    sum_i ||n_i(end)-n_i(start)||_1
      <=mathsf B+(2 sqrt(2)/sqrt(pi))
                    sqrt([p/(p+1)] L_c mathsf B).    (CAG9)

The norm includes integration over a revealed clock tag. It is no
larger if that tag is subsequently forgotten. Mixtures over entrance
centres and cohort labels preserve the same estimate by the triangle
inequality. Boundedness of U and the positive lower covariance justify
localization; CAG7 and CAG4 then remove it by integrable domination.

For fixed c>0, CAG5 makes the right side tend to zero, uniformly over
the magnitude and shape of the actual clock. More generally c may
decrease with alpha provided

    p_alpha mathsf B_alpha log(1/c_alpha)->0.         (CAG10)

This is a source-paid observation stability estimate, not an original
transition-density lower bound.

## 4. The old rare-clock coarse penalty is compatible with small p

AGC A6--A7 gives, on each actual clock fibre and for a conditional mean
`m_i(clock)` of the terminal height, a Gaussian lower component with
factor

    (c/(Lambda+c))^(np/2)(p+1)^(-n/2) m_i(clock)^(-p).

Suppose a structural coarse Gramian event has probability rho_R>0,
with R fixed independently of alpha. Markov's inequality using the
genuine own-height mean permits deletion of bad conditional means at
a threshold `C(1+tau m_j)/rho_R`; the union of the two cohort deletions
is charged. On the remaining fixed positive fraction of that clock
event, the conditional means are bounded by an alpha-independent
number. Therefore every inverse-power factor above tends to one as
p_alpha tends to zero. If c is also varied, require additionally
`p_alpha log(1/c_alpha)->0` for this particular lower bound.

Thus the earlier fixed-power factor of order
`rho_R^(p+1)(1+tau m_j)^(-p)` tends to rho_R. This is a valid improvement
of that source-conditioning cost. It does not create a coarse event
whose probability tends to one, and does not make the clock independent
of its conditional height.

## 5. Exact surviving obstruction: the observation does not become fine

The terminal AGC observation still has covariance

    Sigma_end=(Lambda+c)Gamma-B_end^M.

Even sending c to zero leaves the genuine nonnegative matrix deficit
`Lambda Gamma-B_end^M`. The native global pair barrier controls close
physical endpoints; it does not control labels after this fixed coarse
noise. CAG9 therefore cannot be combined with the usual fine classifier
by declaring its terminal overlap small.

Resetting to an interval beginning at the current physical point removes
that accumulated deficit but incurs exactly AGC A9:

    dSigma_reset=-D[(Lambda+c)I-A]D^T deta.            (CAG11)

The coefficient retains its original base/history dependence. CAG4
controls the coherent HEIGHT martingale birth; it does not control
arbitrary variation of this covariance. Conditioning on the future
actual bracket, or revealing both an earlier Gaussian output and the
noise that links it to the terminal output, would change the experiment
and can reveal the entrance label. No such revelation is used here.

The next executable task is to pay CAG11 by a same-law signed
common-terminal functional, or to construct a terminal-fine observation
with a counterpart of CAG7 that does not condition on the future actual
coefficient bracket. CAG9 is a concrete source-relative estimate for
that task; it is not by itself the missing reset theorem.

Version 1, exact blob c9ff4113267ab2d5880ee80abfd58efbbc5799fb, is
preserved under `../versions/duality_coherent_small_power_adapted_completion_c9ff411.md`.
Its independent complete audit is
`../audits/mollification_audit_coherent_small_power_completion.md`, exact
blob **1a3fb3ba4d413a78bb50a33b112baefbf33579f5**. Version 2 adds
only the native two-height initial-mean improvement CAG5a--b.
