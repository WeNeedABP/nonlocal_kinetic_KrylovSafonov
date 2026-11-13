# A fixed Bellman envelope on finite-rate interior laws and counted sources

Date: 2026-11-13 UTC. Author: /root.
Abbreviation: FRT. Version 1.
Status: auxiliary theorem; independent audit requested.
The target Holder estimate remains unresolved.

## 1. Fixed objects and the exact additional scope

Use IRB's reward, tagged initial law, eta=lambda/8 and classical
values V_n=V_(delta_n,epsilon_n), with delta_n decreasing to zero
and epsilon_n decreasing to zero. The baseline q_* may be either
MBA's smooth constant-core row or GSM v2's smooth all-mark row.
It is held FIXED throughout the control-cutoff limit. Write

    nu(dw)=|w|^(-d-sigma)dw, 0<sigma<2,
    A_U(t,z)=integral |delta_w^2 U(t,z)|nu(dw),
    Y=int_0^H a(t)theta(t,X_t)dt, 0<=Y<=1.

The nonnegative reward weight is supported in (T1,T2), with
0<T1<T2<H and integral a=1. The SAME theta is used on every law.
IRB/GSM supply

    E_b |Y-I|<=D,       E|V_n(0,Z0)-I|<=D+C epsilon_n,       (FRT1)

whenever b is an actually constructed tag-blind even control in
the one original pointwise perturbation margin. The first bound
follows from the original W folded package, not from a change of
occupation. For GSM, D=C alpha^kappa+o_j(1)+e_theta and there is
no original constant-core Hessian error.

Fix 0<=eta'<eta. Let b be an even, tag-blind predictable row
perturbation satisfying

    |b|<=eta',
    sup_(omega,t) integral |b(t,w)|nu(dw)<=M<infinity,
    omega_b(delta):=sup_(omega,t)
           integral_(|w|<delta)|b(t,w)|nu(dw) ->0.             (FRT2)

Here b may depend on the observed phase and common noise history.
Its law is fixed as n varies. We assume its actual law is supplied,
or construct it by the finite-variation likelihood below. The
conclusion is uniform in M except for that existence argument;
the limiting work constant depends on eta-eta', not on M.

The source of the additional scope is simple: b need not vanish
on a neighborhood of zero. Its total small-mark mass is uniformly
vanishing, which controls the cutoff mismatch without a derivative
norm of V_n.

Frozen sources:

- IRB: cc549deae27a08acc7e6b4fc69692714527c0c41;
  independent audit d73c2f526d2606b3cbe66543ca6dbd7d3484bb5a.
- GSM v2: 56bc611c05c4d75045a0b37a1f0ff2e354fced1a;
  root audit e3d268529c3fbc7d441cb5040415586d7461d2a2.
- Existing raw-field count estimates ECW:
  b900943077ffbdf3dfae6c94c3ec95bddbd760a2,
  audit f26eeda894e92566ae21dafa66ee3a67ea8fe836.
  FRT extends a different object, the SAME cutoff-limit Bellman
  envelope. The count-likelihood method itself is not claimed new.

## 2. Actual finite-rate change of law

For completeness, FRT2 permits a direct actual-law construction
from the baseline. Its full jump intensity is q_*(t,Z_-,w)nu(dw)dt
and q_* is bounded below by a positive structural constant.
Let h=b/q_* and use the multiplicative jump likelihood

    L_t=exp{ integral_(0,t] log(1+h_s(w)) N(ds,dw)
                         -integral_0^t integral b_s(w)nu(dw)ds }.
                                                               (FRT3)

Both integrals are well defined by finite absolute mark mass:
|log(1+h)|<=C|h| since 1+h has a fixed positive lower bound.
Construct first on finite annuli. The standard square identity
for this exponential gives

    E L_t^2 <= exp(C M t),

because integral h^2 q_* nu<=C integral |b|nu<=CM.
Thus the annular likelihoods converge in L1 to a true likelihood,
conditionally with mean one for every starting state. Equivalently
one may use the absolutely summable jump logarithm and this
uniform square bound. The initial joint law of (I,Z0) is unchanged.

Under this likelihood the actual jump compensator is (q_*+b)nu dt.
The change of the small-mark drift is integral_(|w|<=1)w b nu,
which is absolutely convergent by FRT2 and equals zero by evenness.
Thus the full kinetic generator has exactly row q_*+b and X'=V.
No hidden compensator drift is inserted.

If b is specified as a predictable functional of the observed
history, the same functional defines this changed law. It may
not use the hidden bit. The original pointwise folded comparison
and structural moment bounds therefore prove FRT1 on this actual
law as well. This argument does not assert existence for arbitrary
infinitely active measurable controls outside FRT2.

## 3. Curvature on the fixed changed occupation

Put E_b for this ONE law. The classical Bellman equation gives

    E_b integral_0^H [J_n V_n-L_b V_n](t,Z_t)dt
           =E V_n(0,Z0)-E_b Y <=2D+C epsilon_n.              (FRT4)

This is Dynkin's formula on its actual occupation, using V_n(H)=0.
At fixed n the drift is bounded, so bounded localization removes
the full-tail martingale stopping. The old law is not substituted.

For V_n in [0,1], |delta_w^2 V_n|<=2. On |w|>=delta_n,

    J_n V_n-L_b^(>=delta_n)V_n
       >=(eta-eta')/2 A_(V_n,>=delta_n)-C epsilon_n.

On |w|<delta_n the absolute residual is at most
omega_b(delta_n). Therefore

    E_b integral_0^H A_(V_n,>=delta_n)(t,Z_t)dt
       <= C_(eta-eta') [D+epsilon_n+H omega_b(delta_n)].       (FRT5)

IRB/GSM give local uniform convergence V_n->V_infinity,
independently of this changed law. Fatou on the FIXED measure
dt Law_b(Z_t)(dz)nu(dw) now yields

    E_b integral_0^H A_(V_infinity)(t,Z_t)dt
                         <=C_(eta-eta') D.                   (FRT6)

The constants have no classical derivative norm and no remaining
control cutoff. One must first fix b and its small-mark modulus.
This does not justify an arbitrary triangular b_n whose omitted
small-mark mass fails to tend to zero.

## 4. Pre-reward fidelity, variation and jump energy

For t<=T1, the classical drift of V_n(t,Z_t) is
-J_n V_n+L_b V_n. The preceding estimate gives its pointwise
upper bound C epsilon_n+omega_b(delta_n). Its expected total
variation is also bounded:

    E_b integral_0^T1 | -J_n V_n+L_b V_n |dt
       <= C_(eta-eta') [D+epsilon_n+H omega_b(delta_n)].        (FRT7)

Indeed J_n>=0; solve FRT4 for E integral J_n, bound
|L_b| by eta'/2 times truncated curvature plus omega_b, and use
FRT5. The same argument bounds the whole horizon's J_n and
L_b integrals separately.

Binary affinity |u-I|=I+(1-2I)u for u in [0,1] and the bounded
square identity for (V_n-I)^2 now give

    sup_(t<=T1) E_b |V_n(t,Z_t)-I|
       +E_b integral_0^T1 integral
          |V_n(t,X_t,V_t+w)-V_n(t,Z_t)|^2
                       (q_*+b)(t,w)nu(dw)dt
       <= C_(eta-eta') [D+epsilon_n+H omega_b(delta_n)].        (FRT8)

The bit belongs to the initial sigma field; the same common
martingale construction remains valid with it included.

Bounded convergence for the first term and same-law Fatou for
the second show

    sup_(t<=T1) E_b |V_infinity(t,Z_t)-I|
       +E_b integral_0^T1 integral |Delta_w V_infinity|^2
                                  (q_*+b)nu(dw)dt
                         <=C_(eta-eta') D.                   (FRT9)

Subtracting the vanishing deterministic upper-drift bound makes
each approximant a supermartingale on [0,T1]. Conditional bounded
convergence yields a bounded supermartingale V_infinity(t,Z_t)
under this fixed changed law. No pointwise classical transport
derivative of the limit is asserted. In particular FRT7 is an
approximant variation bound, not an unexplained identification of
a limiting classical drift.

## 5. A genuine even receiving channel and terminal count weights

Choose a normalized smooth Student density
r(v)=c_m <v>^(-m), m=d+sigma, and g(v)=c r(v) with c>0 small.
Reserve the genuine even finite channel

    j(v,w)dw=g(v)[r(v+w)+r(v-w)]dw,
    a_ch(v,w)=j(v,w)|w|^(d+sigma),                            (FRT10)

so that a_ch<=q_* and its total rate is 2g(v)<=ell_*.
The inequality follows from
|w|<=C<v><v+w> and its reflected version, with c chosen small.
The baseline can be realized with this marked channel and the
positive even residual; both retain the smooth all-mark
construction at the fixed index. This fixes one actual baseline
law and one actual channel count N_t, including BOTH the product
and reflected parts.

Choose a fixed gamma>1 with

    (gamma-1)||a_ch||_infinity<=eta'<eta.                       (FRT11)

The changed row b_gamma=(gamma-1)a_ch satisfies FRT2:
its total mark mass is bounded and the mass of its physical
density inside delta is O(delta^d), uniformly in the sender.
Its actual likelihood, on the marked baseline construction, is

    L_H^gamma=gamma^(N_H)
                 exp[-(gamma-1)integral_0^H 2g(V_t)dt].        (FRT12)

The bounded channel intensity makes this a true likelihood with
all fixed moments. It changes precisely the marked channel
rate to gamma times its old rate, retaining every other jump.
The initial tagged law is unchanged. Thus for any nonnegative
path functional G,

    E_0 gamma^(N_H) G
       <=exp[(gamma-1)ell_*H] E_(b_gamma) G.                    (FRT13)

Combining this with FRT6 and FRT9 gives, for the SAME V_infinity,

    E_0 gamma^(N_H) integral_0^H A_(V_infinity)(t,Z_t)dt <=C D,
    sup_(t<=T1) E_0 gamma^(N_H)|V_infinity(t,Z_t)-I|<=C D.       (FRT14)

The entire actual optional jump-energy sum up to T1 obeys the
same bound. To see this, use FRT13 with that nonnegative path
functional and then compensate under the changed law; its
actual intensity is q_*+b_gamma, precisely the intensity in FRT9.
The count in FRT14 is the FINAL continued count N_H. It is not
incorrectly interchanged with an incoming count in a stopped
raw-field product formula. The globally bounded Bellman field
and the true path likelihood justify this stronger convention.

## 6. Actual source descendants

Mark the product half g(v)r(y)dy of FRT10. Its count N^prod
is at most N. The actual colored source measure is

    Sigma_i(ds,dx,dy)
       =E_0[1_(I=i)g(V_s)delta_(X_s)(dx)]ds r(y)dy.             (FRT15)

Each source-born descendant uses the SAME full baseline q_*
from its actual receiving state (s,x,y), retaining all later
physical jumps and the original bit. Campbell's formula and
the strong Markov property identify these descendants with the
future of the actual marked baseline path at every product event.

For example,

    E_0 sum_(product S<=H) integral_S^H A_(V_infinity)(t,Z_t)dt
       <=E_0 N_H integral_0^H A_(V_infinity)(t,Z_t)dt <=C D,     (FRT16)

because n<=C_gamma gamma^n. Likewise for each t<=T1,

    E_0 sum_(product S<=t)|V_infinity(t,Z_t)-I|<=C D.            (FRT17)

These are finite/count-weighted descendant budgets on a literal
source law. There is no substituted copied source, no unrecorded
receiver, and no variation of V_infinity with the source count.

They are upper bounds on error and work. They supply no lower
bound on overlap of the two colored spatial source descendants.
Accelerating a channel beyond FRT11 is also outside this linear
budget. A larger finite-rate transfer with a power loss may be
possible by a separate moment argument, but it is not asserted
here.

The unresolved action is to combine these same-test source budgets
with a structural spatial communication mechanism. Positivity at
each fixed smooth index, or close sample paths against changing
Borel decoders, does not supply that mechanism.
