# Actual product births can retain a first-order second resolvent increment

Date: 2026-11-09 UTC. Author: `/root/receiving_trace`.
Abbreviation: PSR.
Status: **written kinetic operator obstruction; independent audit requested**.

SCW gives genuine copied birth-time regularity and a first-order weak
source commutator. One proposed use was to transfer an additional
generator onto the time-integrated actual birth intensity, making
`B(R_h-Id)^2 C/h` small for every smooth copied loss. The example below
shows that this improvement is not uniform over the allowed physical
rows, even for an ACTUAL first product source with a fixed receiver.

The construction is kinetic, has the full stable tail, uses smooth
increment-even rows with fixed bounds, and retains exact physical time
and the true terminal cap. The nonzero term persists for a smooth time
cutoff strictly inside the birth strip, so it is not a birth-edge
artifact. It is an obstruction to a GENERIC copied-test estimate.
The chosen loss is not the optimal posterior loss of a native near-bit
family; no target counterexample or posterior-specific impossibility
is asserted.

## 1. Uniform physical rows and the unchanged actual source

Fix `d=1` and any `0<sigma<2`. Write

    L_nu exp(i xi v)=-c_sigma |xi|^sigma exp(i xi v),
    nu(dw)=|w|^(-1-sigma)dw,       c_sigma>0.

Choose a positive, smooth, nonconstant `2pi`-periodic function q.
For example `q(y)=q_0+alpha cos(y)` with fixed
`0<alpha<q_0/2` is sufficient. Put

    q_e(v,w)=q(v/e),
    G_e=partial_t+v partial_x+q(v/e)L_nu,
    h_e=e^sigma/c_sigma.                              (PSR1)

Every row is smooth and increment-even, with the SAME lower and upper
constants and the full receiving tail. Its derivatives are not bounded
uniformly in e; no such bound is a hypothesis of the target.

The velocity process can be constructed by the usual bounded positive
time change of the symmetric stable process, and position is its time
integral. The time-change clock is bounded above and below by fixed
multiples of physical time, so the law is conservative. Equivalently
use its common Hunt realization for this smooth row. Start from the
fixed compact phase point `(0,0)`.

Choose one fixed Student probability `r_ell` on velocity and a smooth
nonnegative compactly supported incoming multiplier kappa. Reduce
kappa so that

    JF(t,x,v)=kappa(v)int r_ell(v')F(t,x,v')dv'        (PSR2)

is dominated by EVERY row in PSR1. This uses only the common lower
bound, as in PSC1. Mark this source among the original jumps; do not
add a reset to the law. Let S be its first event after time 0, and
fix a sufficiently short birth strip `[a,b]` with `0<=a<b<T`.
One may take `a=0`; a later positive a changes only the survival
notation. The exact first-birth measure on that strip is

    B_e(dt,dx,dv)=1_(a<t<b)dt m_(e,t)(dx)r_ell(v)dv,
    m_(e,t)(dx)=int Law(Z_t in dx dv;S>t)kappa(v).
                                                               (PSR3)

The first-source survival is retained. If the source is first armed
at a positive a instead, replace `S>t` by that corresponding actual
first-source flag throughout; the argument is unchanged.

The strip and source can be fixed so that, uniformly in e,

    m_(e,t)(total)>=m_*>0,       a<=t<=b.             (PSR4)

Here is a direct verification. Make kappa bounded below on a fixed
large incoming ball. The even full upper row gives the uniform exit
estimate `P(sup_(s<=b)|V_s|>R)<=C b R^(-sigma)` from the fixed
initial velocity: split off jumps larger than R and apply the L2
martingale maximal estimate to the bounded jumps. Also
`P(S<=b)<=||kappa||_infinity b`. Choose the fixed ball/strip so the
sum of these errors is at most one half. This proves PSR4.
In particular `p_e=B_e(total)` stays bounded below by a fixed
positive number. Its exact value need not converge.

No tag is needed for the operator calculation. If it is desired to
view the test below as a squared-loss test of SCW14, set the ORIGINAL
immutable tag equal to zero and specify its bounded output estimator.
That estimator will not be called the Bayes posterior.

## 2. A periodic resolvent identity with a strict sign

On the velocity torus with normalized Lebesgue mean, define

    A exp(i n y)=-|n|^sigma exp(i n y),
    R=(Id-q A)^(-1),
    u=R q,
    H=(R-Id)R q.                                    (PSR5)

These are well-defined smooth periodic functions. Indeed

    T=q^(-1)-A

is positive self-adjoint on periodic L2, with bounded inverse, and
`R=T^(-1)q^(-1)`. In particular `u=T^(-1)1`. Smoothness follows
from the Fourier elliptic equation and bootstrap, since q is smooth.

The mean of H has the EXACT identity

    mean(H)=mean(u A u)
           =-sum_(n!=0)|n|^sigma |u_hat(n)|^2<0.      (PSR6)

To prove it, self-adjointness gives

    mean(Ru)=<1,T^(-1)q^(-1)u>
            =<u,q^(-1)u>=mean(u^2/q).

Multiplying `u/q-Au=1` by u gives
`mean(u^2/q)-mean(u)=mean(u A u)`. Since `H=Ru-u`, this is PSR6.
Equality would force u constant, and then `u/q=1` would force q
constant. Thus the sign is strict for every chosen nonconstant q.

For a coefficient check, when `q=q_0+alpha cos(y)`, the convergent
resolvent expansion gives

    mean(H)=-alpha^2/[2(1+q_0)^2]+O(alpha^3).         (PSR7)

The strict sign in PSR6, not the expansion, is used below.

## 3. Exact Bloch calculation at the resonant mean age

Fix a nonzero macroscopic velocity frequency xi. Put `delta=e xi`
and introduce the periodic multiplier

    A_delta exp(i n y)=-|n+delta|^sigma exp(i n y),
    R_delta=(Id-q A_delta)^(-1).

For a periodic smooth g, the full physical velocity generator obeys

    h_e q(v/e)L_nu[exp(i xi v)g(v/e)]
       =exp(i xi v)q(v/e)(A_delta g)(v/e).           (PSR8)

Hence the UNCAPPED physical resolvent at mean age h_e, when applied
to this bounded Bloch function, acts exactly as R_delta. This can
be verified by the resolvent equation and stopped Dynkin; smooth
periodic solutions are bounded, and the resolvent equation has a
unique bounded solution under the conservative Markov law.
Kinetic transport is still present in G_e, but vanishes on these
velocity-only tests. It has not been replaced by another dynamics.

Since `A_delta 1=-|delta|^sigma`,

    (R_delta-Id)1=-|delta|^sigma R_delta q,
    (R_delta-Id)^2 1
       =-|delta|^sigma (R_delta-Id)R_delta q.        (PSR9)

The periodic functions
`H_delta=(R_delta-Id)R_delta q` converge to H in periodic L2.
For completeness, the multiplier estimate

    sup_n abs(|n+delta|^sigma-|n|^sigma)/(1+|n|^sigma)
                         <=C(|delta|+|delta|^sigma)

shows that `A_delta-A` tends to zero in operator norm from periodic
H^sigma to L2. The inverses of `q^(-1)-A_delta` are bounded from
L2 to H^sigma uniformly for small delta: their positivity gives
the L2 bound, and their equation gives the H^sigma bound. The
resolvent identity then proves the asserted L2 convergence.

Combining PSR8--9 yields the exact formula

    [(R_(h_e)-Id)^2 exp(i xi v)]/h_e
       =-c_sigma |xi|^sigma exp(i xi v)H_delta(v/e).
                                                               (PSR10)

The symbol `R_(h_e)` in this section is the actual uncapped physical
resolvent, not an independent copy or a coefficient-frozen law.

## 4. Averaging the TRUE product receiver preserves the term

Student r_ell and its derivative are integrable. Periodization gives

    int r_ell(v)exp(i xi v)H_delta(v/e)dv
            -> mean(H) int r_ell(v)exp(i xi v)dv.    (PSR11)

One direct proof sets
`f(v)=r_ell(v)exp(i xi v)` and writes the left side as

    int_0^(2pi) H_delta(y)
             [e sum_(n in Z) f(e(y+2pi n))]dy.

The bracket converges uniformly to `(2pi)^(-1)int f`, with error
at most `C e ||f'||_1`; this is the elementary translated Riemann
sum estimate. The uniform L2 bound and convergence of H_delta then
give PSR11. No convergence of a physical phase density is invoked.

The Fourier transform of r_ell is strictly positive at every finite
xi: its standard positive Gaussian-mixture integral follows directly
by writing the Student power as a Gamma integral. Thus PSR6 and
PSR10--11 give

    lim_(e downarrow0) int r_ell(v)
            [(R_(h_e)-Id)^2 cos(xi v)]/h_e dv
       =-c_sigma |xi|^sigma mean(H) rhat_ell(xi)>0.  (PSR12)

All quantities in this positive constant are fixed independently
of e. The obstruction is not a small change in the source rate.

The same proof also works with a fixed even smooth COMPACT receiver,
as in SCW's original source hypotheses. Choose any such probability
with integrable derivative, then choose a sufficiently small nonzero
xi so its Fourier transform is positive (by continuity at zero).
The Riemann-sum argument is unchanged, and domination by the physical
row is easier on the two fixed compact velocity supports. Thus the
Student receiver is not essential to the obstruction.

## 5. A fixed genuine copied loss and the true terminal cap

Fix any positive observation scale tau_* and the genuine TFV kernel
`C=k_(tau_*)`. Its velocity marginal has Fourier multiplier

    chi_C(xi)=exp(-A_0 c_sigma tau_* |xi|^sigma)
                                      rhat_H(xi)>0.

Take the bounded smooth output test

    psi(o)=[1+eta cos(xi o_v)]/2,       0<eta<1,
    F=C psi=[1+eta chi_C(xi)cos(xi v)]/2.           (PSR13)

It is a legitimate smooth copied squared-loss test: with initial
tag zero, the output estimator `sqrt(psi)` has loss psi. It is not
the optimal estimator of that constant tag.

Let `R_h^T` be the COMPLETE time-augmented physical resolvent capped
at T with its true phase frozen, exactly as in RSE. For a birth time
s<=b, the uncapped/capped difference on bounded F is at most
`2||F|| exp(-(T-s)/h)` for one resolvent. For two resolvents, the
operational age is gamma two and the bound is
`2||F||[1+(T-s)/h]exp(-(T-s)/h)`. Consequently

    |B_e[(R_h^T-Id)^2-(R_h-Id)^2]F|
       <=C p_e[1+(T-b)/h]exp(-(T-b)/h).             (PSR14)

This is a full true-phase cap comparison, not a replacement by a
common cemetery. Divide by h and use `h=h_e`; the difference tends
to zero. Since the actual birth measure has the exact product factor
PSR3, its remaining action is p_e times the velocity average in
PSR12. Therefore

    liminf_(e downarrow0)
        B_e(R_(h_e)^T-Id)^2 C psi /h_e >0.          (PSR15)

The source interval and its full first-source intensity have both
been retained. No formal time integration by parts has removed an
endpoint.

## 6. The effect survives strictly inside the birth interval

Choose a nonzero smooth `chi>=0` supported strictly inside `(a,b)`,
with `chi<=1`, and replace the output test by `chi(t)psi(o)`.
It can again be a smooth squared-loss test by choosing chi as the
square of a smooth bump. Keep the exact observed physical time.

The same positive limit persists with the actual birth mass p_e
replaced by

    p_(e,chi)=int_a^b chi(s)m_(e,s)(total)ds
                   >=m_* int chi>0.                (PSR16)

Here are the possible time-error terms explicitly. For a velocity
test phi and a time-homogeneous physical law,

    R_h[chi phi](s,v)
       =int_0^infinity e^(-r)chi(s+hr)P_(hr)phi(v)dr,
    R_h^2[chi phi](s,v)
       =int_0^infinity r e^(-r)chi(s+hr)P_(hr)phi(v)dr.

Taylor-expand chi to first order. The zeroth-order term is
`chi(s)(R_h-Id)^2phi`. The first-order term is exactly

    2h chi'(s)R_h^2(R_h-Id)phi.

For `phi=exp(i xi v)`, PSR9 bounds `(R_h-Id)phi` by
`C|delta|^sigma=O(h_e)` in sup norm, so this term is `O(h_e^2)`.
The second-order Taylor remainder is also `O(h_e^2)`, because the
exponential/gamma age moments are finite. The velocity-constant part
of F has the same `O(h_e^2)` bound. These errors are uniform in the
actual birth time and state.

The test vanishes for times at or beyond T. Hence its complete-cap
and uncapped actions actually agree; alternatively PSR14 suffices.
PSR16 and PSR12 now prove the strict-interior analogue of PSR15.
The surviving first-order term cannot be attributed to a birth,
terminal, or time-cutoff boundary layer.

## 7. Exact implication and remaining native question

There is no uniform estimate

    |B(R_h^T-Id)^2 C psi|/h <= C_C h^delta_*

with `delta_*>0` on the class of actual smooth bounded-row product
sources and smooth copied tests just described, even at one FIXED
positive copy scale. The conclusion also excludes replacing the
right side by a uniform modulus tending to zero in h.

SCW's birth-time regularity remains valid in this example. Its
derivative test differentiates the compact incoming kappa, not the
rapidly varying row. After one more physical evolution, the freshly
reset velocity prior changes its correlation with that row on the
resonant age `e^sigma`. The exact negative micro-resolvent energy in
PSR6 is what survives in the second prior increment.

The example does NOT assert the same lower bound when psi is the
CURRENT optimal copied posterior loss in MRA. Nor does it furnish
the single native folded field, fixed-horizon near-bit estimates,
or terminal communication failure required for a target refutation.
Any successful cancellation must therefore use additional native or
posterior-specific structure; actual source-time regularity alone
does not supply the proposed generic second-order estimate.

Frozen comparison inputs:

- SCW, `actual_source_commutator_and_copied_birth_time_regularity.md`,
  `6cb0c6842ea7db8081ee4385c8851b937975a7bb`.
- QSR v2, `quantitative_copied_source_refit_from_time_regular_birth.md`,
  `021ee2f2971ff65903a2f6c544bf7c9f722fa710`.
- RSE, `complete_resolvent_scale_markov_and_posterior_energy.md`,
  `efc2329ebdb49d3d6bd016154da3709ecf9ffa05`.
- MRA, `changing_mean_age_copied_resolvent_and_prior_commutator.md`,
  `2e6bf3bf6cf8aa7730627a47fee37f1771f4f072`.
- PSC, `product_birth_scores_control_short_actual_age_current.md`,
  `03efad28fe1f52d423ce4253a6cde9c6dc1738c4`.
