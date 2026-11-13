# A natural-law classical reward adjoint has linear counted and recent fidelity

Date: 2026-11-13 UTC. Author: /root/smooth_baseline.
Abbreviation: **NLA**. Version 2, frozen candidate; independent audit requested.
Revision: explicitly records GSM's global fixed-j derivative bounds for
reward smoothing; fixes the CWF source path; sets r_0=r for the HVR
seeded product interface. Version 1 is blob
869133cc5d3988fc96c9a54b1f768e4d1b76980d.
Scope: an exact classical linear adjoint on the SAME natural law, with
linear native fidelity on its actual product-source descendants.
No source-current sign, spatial communication theorem, or target
regularity estimate is claimed.

## NLA1. Sources, law, and fixed order

Exact inputs read:

- GSM v2, notes/gray_band_exit_and_all_mark_smooth_baseline.md,
  56bc611c05c4d75045a0b37a1f0ff2e354fced1a;
  root audit e3d268529c3fbc7d441cb5040415586d7461d2a2.
- CWF, research/2026-11-10-transport/notes/
  native_count_weighted_fold_and_uniform_mixture_fidelity.md,
  41e902b8db9f8a77f6255e2abbb16c97e4156c9e.
- GSR, 3e8d0d10144da0b1b380ba4f0c4e7e58f1cf2cf4,
  root audit 5eb47ecbf978f31a926521f7955d11aacd89755c.
- RPT, 5aacd0b9148bc27869f1a364911f2effb49a4aeb,
  for the full-tail relative natural-Student estimate.
- DCA, e84ea6dec7d61ccef9a2b2b6c5cadbf5b229b646,
  for genuine FIRST-source product starts and observed birth time.
- PRS v2, f120a649cca1330799b33b2e262f122b671f4a2d,
  audit 9badf1e00010444b231ed785e69b3e2ca23d8269.
  The present harmonic conditional-expectation argument is stronger
  than PRS's absolute-supremum estimate; no Bellman curvature is used.

Fix alpha and then one CPB classical index j. Let q_s be GSM's
all-mark smooth even row, with structural positive upper and lower
bounds and fixed-j bounds for all phase/time derivatives and scaled
mark derivatives. Let W=W_j and f=clip_[0,1]W.

Use the native initial tagged family and its genuine first-source
product cohort, retaining its original birth coordinate S. Its
velocity density r_0 is fixed and independent of S,X,I. For the
HVR seeded-product application choose the first genuine natural
product source with r_0=r, where r is defined in NLA1 below. The
construction and fidelity proof also permit another fixed r_0,
but that would change the initial transformed receiver. The total
first-source mass is bounded below by a structural positive constant;
one may normalize that ONE finite mass, retaining both colors and
all birth fibers. The first-source selection has multiplicity at
most one. Its common continuation is the full q_s law, including
every later jump.

If the gray-stop construction is used, retain a predictable gate
S<=tau_box cap tau_gray, including an exit-causing source jump.
The original positive source masses survive for small alpha:
discarding an earlier gray event costs O(alpha), and discarding an
earlier box event costs the inherited o_j(1). The existing compact
sender and first-source survival bounds give the same positive
per-color source mass on the same fixed birth-time strip. No receiver
cutoff or conditioning on later survival is imposed.

Choose a structural strip H and times

    S<=T0<T1<T2<H.

All current physical times considered below are before T1. The
future reward will be supported inside (T1,T2). The ordinary decoder is

    r(v)=c< v >^(-m),  m=d+sigma>1,
    g(v)=epsilon_0 r(v),  a_*=int r(v)g(v)dv,
    eta(v)=r(v)g(v)/a_*,
    theta_j(t,x)=int eta(y) f(t,x,y)dy.                            (NLA1)

Take epsilon_0 structurally small so that the even channel
g(v)[r(y)+r(2v-y)]dy fits inside the lower row, reserving any
preexisting finite channels simultaneously. The product half
J(v,dy)=g(v)r(y)dy is genuinely marked.

The prescribed order remains: alpha fixed, then j and all individual
smooth approximations; positive copy floors/source ages are fixed
before the native classical errors are removed. Constants in native
fidelity bounds below contain no individual derivative norm.

## NLA2. The gray stop preserves the counted CWF input linearly

Write tau=tau_box cap tau_gray and G for a gray exit by H no later
than the box exit. Let N count the product J events, including the
actual receiving jump when it causes tau. Continue its original
bounded-intensity count after tau when N_H is used.

GSM gives the same stopped folded decomposition as CPB/CWF,

    H_W(t cap tau)=H_W(0)+M_t-K_t
                    +int_0^(t cap tau) a_j(r)dr,
    dK>=c A_W 1_(r<tau)dr,   a_j=h_j+O(alpha^2),                  (NLA2)

and its original sharp overshoot satisfies
E O_j^2<=C alpha^2+o_j(1). Its stopped clipped near-bit, drift,
curvature, and product-receiver deficits have budget
C alpha+o_j(1). These are direct consequences of the pointwise
folded inequality for q_s on good senders, not a comparison of
occupation measures with the old rough-row law.

CWF's product calculation applies at this same tau. At a selected
jump, H_- dN+Delta N Delta H is dN times the ACTUAL receiving H.
Consequently

    E[N_(H cap tau) H_W(H cap tau)]
       =-E int N_-dK + E int N a_j dt
          +E int_0^(H cap tau) int J(V_t,dy) H_W(t,X_t,y)dt
       <= C alpha+o_j(1).                                        (NLA3)

The receiver is bounded above by |f_y-I|. Count moments are
structural because the original J intensity is bounded.
At the terminal state,

    N_(H cap tau) H_W(H cap tau)
       >= (1/4)N_tau 1_G - N_(H cap tau) O_j.

Cauchy--Schwarz with the SHARP overshoot square therefore yields

    E[N_tau 1_G]<=C alpha+o_j(1).                                 (NLA4)

The expected number of later original J events, conditionally at
tau, is at most g_max H. Since P(G)<=C alpha+o_j(1),

    E[N_H 1_G]<=C alpha+o_j(1).                                   (NLA5)

This removes a possible spurious square-root loss at the new gray
stop. For the original box exit, Cauchy--Schwarz still gives
E[N_H 1_(tau_box<=H)]=o_j(1), using its inherited probability
error and structural count second moment.

The rest of CWF's algebra is unchanged at tau. In particular,
the counted folded clock, both counted convex clipping compensators,
and counted clipped drift are paid linearly. Pairing the even
channel then gives

    E int_0^(H cap tau) (1+N_t)
         int J(V_t,dy)|f(t,X_t,y)-I|dt
                          <=C alpha+o_j(1).                      (NLA6)

For completeness, the receiving estimate with N follows from

    int K_even(v,dy)|f_y-I|
       =2g(v)|f_v-I|+(1-2I)L_(K_even)f,

the counted clipped curvature, and the counted live error.
Those counted quantities follow from NLA3 exactly as CWF7--13:
the favorable negative K term is kept until the estimate, and
the two nonnegative clipping receiver terms are discarded only
with their favorable signs. Localization in count/compensators
is removed using N_H O_j integrability. No new receiver-overshoot
estimate or finite first velocity moment is inserted.

These integrals also hold on the genuine first-source cohort.
Indeed its whole future is a restriction to ONE actual first-source
event, with multiplicity at most one. Its postbirth product count
is bounded by the original whole-path count. Integrating in its
observed birth S and later physical time is therefore bounded by
the corresponding original nonnegative path integral. Normalizing
the fixed positive total mass changes only a structural constant.
The original source's true receiving value and all later futures
are retained.

## NLA3. Exact natural transformation and counted spatial fidelity

Set

    V_g(t,x,v)=L_(q_s)g(v)/g(v),  |V_g|<=C.

The full-tail RPT estimate is uniform over bounded even rows.
Transform the product start by
r_0^g(v)=r_0(v)g(v)/a_0, a_0=int r_0g>0.
For the HVR choice r_0=r, one has a_0=a_* and r_0^g=eta.
Thus its transformed initial phase law is EXACTLY m_0 tensor eta,
as required for HVR's zero initial product defect.
The whole-prefix density relative to the original product-born
q_s continuation is exactly

    Z_t^g=g(V_t)/a_0
             exp[-int_S^t V_g(r,X_r,V_r)dr] <=C_H.                 (NLA7)

The transformed law Q^g has the SAME actual paths and exits.
Its marked product channel is the constant-rate a_* reset with
receiver eta. The new product count, still called N, has deterministic
compensator a_*(t-S) after birth. There is no assertion that its
future trajectories are independent of the event times.

At a fixed pre-exit t, retain the endpoint g(V_t) in NLA7.
Binary affinity and the bounded g receiver give

    g(v)|theta_j(t,x)-I|
       =g(v)int eta(y)|f(t,x,y)-I|dy
       <=C int J(v,dy)|f(t,x,y)-I|.                                (NLA8)

Multiply by (1+N_t), integrate, and use NLA6. After the gray
exit, the bounded field contributes at most
C E[(1+N_H)1_G], which is linearly paid by NLA5 and the bounded
whole-path density. After the original box exit its contribution
is o_j(1). Therefore on the complete unstopped natural law,

    E^g int_S^H (1+N_t)|theta_j(t,X_t)-I|dt
                         <=C alpha+o_j(1).                       (NLA9)

In particular there is NO alpha^kappa velocity-truncation loss.
The sharper statement comes from this natural endpoint-g
cancellation. GSM10 concerned a different unweighted law and
decoder and is not used as a substitute.

The same proof works for the normalized finite first-source
family retaining S. There is no additional Campbell multiplicity.

## NLA4. A direct global classical construction on the non-even natural row

The transformed velocity generator, on smooth bounded phase tests, is

    L^g F = b^g(t,z).grad_v F
       +int [F(x,v+w)-F(z)-1_(|w|<=1)w.grad_v F(z)]
                  q_s(t,z,w)g(v+w)/g(v) nu(dw),
    b^g=int_(|w|<=1) w q_s(t,z,w)[g(v+w)/g(v)-1]nu(dw).            (NLA10)

All physical tails are retained. The full row is generally NOT
increment-even; the canonical drift in NLA10 is not discarded.

Every logarithmic derivative of the natural g is bounded. On
|w|<=1 the ratio g(v+w)/g(v) is bounded above and below uniformly,
and every phase derivative of the ratio minus 1 is O(|w|).
Thus b^g and all its phase/time derivatives are bounded
(individually in j), because its differentiated integrands are
O_j(|w|^2)nu(dw). The small-mark row has positive structural
bounds and GSM's scaled-mark derivative estimates.

Reserve a small constant positive core q_0 below that small row.
For the positive residual c(t,z,y), |y|<1, apply GSM's radial
tail inversion separately in every direction:

    int_R^1 c(t,z,r theta)r^(-1-sigma)dr=|w|^(-sigma)/sigma,
    F(t,z,w)=R theta,  theta=w/|w|.

The pushforward is precisely c(t,z,y)1_(|y|<1)nu(dy).
The implicit-differentiation proof in GSM gives, for every phase
derivative order k,

    |D_z^k F(t,z,w)|<=C_(k,j)min(|w|,1),
    int min(|w|^2,1)nu(dw)<infinity.                              (NLA11)

The map F is no longer odd, which causes no missing drift:
use the compensated Poisson integral for ALL auxiliary marks.
Its generator is exactly the small physical compensated integral
in NLA10. Add the independent constant truncated stable core and
the explicit drift b^g, together with dX=Vdt.

The resulting small-jump SDE has globally L2-Lipschitz jump
amplitudes and drift with bounded derivatives apart from the
linear kinetic drift. Picard iteration constructs a unique
nonexplosive flow. Its phase derivatives of every fixed order
have finite moments by differentiating the SDE and using NLA11.
Consequently its evolution maps bounded smooth phase functions
to bounded smooth functions, with finite C_b^k bounds on each
fixed time strip, individually in j.

For the large row, the elementary natural-tail convolution bound is

    sup_v int_(|w|>1) g(v+w)/g(v) nu(dw)<infinity.                  (NLA12)

One proof splits |v+w|<=|v|/2, where |w| is comparable to |v|
and integrability of g pays the receiving region, from its
complement, where g(v+w)<=C g(v); bounded v is immediate.
For every phase derivative A,
|D_z^A[g(v+w)/g(v)]|<=C_A g(v+w)/g(v).
The bounded q_s derivatives and NLA12 therefore imply

    ||B_t F||_(C_b^k)<=C_(k,j)||F||_(C_b^k),
    B_t F=int_(|w|>1)[F(z+(0,w))-F(z)]
                         q_s(t,z,w)g(v+w)/g(v)nu(dw).              (NLA13)

This is a bounded finite-activity perturbation at every C_b^k
level. One may construct its actual paths by interlacing a
dominating scalar proposal clock and sampling its normalized
state-dependent jump kernel. No uniform first moment of the
large receiving row is required. The Duhamel series against
the small-jump evolution converges with factorial bounds in
each C_b^k norm, and agrees with that actual common process.
This also proves uniqueness of the smooth backward evolution.

The kinetic drift is unbounded in v. Accordingly no global
sup-norm C_0-semigroup assertion is needed. Time continuity of
the series and its phase derivatives is local in phase, proved
by the flow and dominated convergence. For smooth forcing,
the dynamic-programming identity on [t,t+h] and spatial Dynkin
formula for the frozen smooth function at t+h give the local
time derivative. Small marks use the bounded second derivatives,
and large marks use NLA12. The resulting backward solution is
C^1 in time, smooth in phase, and satisfies the generator equation
pointwise. Its finite phase derivative norms may depend on j.

## NLA5. The same-law future reward and harmonic adjoint

At fixed j choose a positive mollification theta_tilde_j with

    0<=theta_tilde_j<=1,
    ||theta_tilde_j-theta_j||_infinity<=epsilon_j,

and bounded derivatives of all orders. GSM v2 Section 1 uses a
fixed-j W_j compact in phase on [0,H+1], with bounded GLOBAL
first time and position derivatives. Since clipping is 1-Lipschitz
and eta is a probability density, including its complete tail,

    |theta_j(t,x)-theta_j(t',x')|
      <=||partial_t W_j||_infinity |t-t'|
          +||grad_x W_j||_infinity |x-x'|.

Thus theta_j is globally uniformly continuous on this strip;
no derivative of the clipping map or velocity-tail truncation
is used. Freeze time endpoints before mollifying. Let epsilon_j tend to zero in
the native classical passage. The original theta_j remains the
decoder used in the native fine-face argument.

Choose a smooth a(t)>=0 supported inside (T1,T2), with int a=1,
and put

    Y_j=int_T1^T2 a(t)theta_tilde_j(t,X_t)dt,
    U_j(t,z)=E^g_(t,z) int_t^H a(r)theta_tilde_j(r,X_r)dr.           (NLA14)

By NLA4, U_j is a globally bounded classical solution of

    (partial_t+v.grad_x+L^g)U_j=-a(t)theta_tilde_j(t,x),
    U_j(H,z)=0,
    0<=U_j(t,z)<=int_t^H a(r)dr<=1.                               (NLA15)

Before T1 it is EXACTLY harmonic, and for the same actual
product-born natural law and filtration, including I,

    U_j(t,Z_t)=E^g[Y_j | F_t],
    |U_j(t,Z_t)-I|=E^g[|Y_j-I| | F_t],   S<=t<=T1.                (NLA16)

The second equality uses I in {0,1}, not Jensen with a lost
constant. The rule for U_j contains no hidden-tag dependence.

Let d_j=C alpha+o_j(1)+C epsilon_j, with a nonnegative explicit
native error substituted for o_j(1). From NLA9,

    E^g[(1+N_H)|Y_j-I|]<=C d_j.                                  (NLA17)

Indeed |Y_j-I|=int a(t)|theta_tilde_j(t,X_t)-I|dt exactly.
The deterministic count compensator gives
E[N_H | F_t]=N_t+a_*(H-t), so the final count is paid by NLA9
at the reward time. This argument does not tilt the row.

In particular E|U_j(t,Z_t)-I|<=C d_j at every pre-reward time,
including random-start conditional/aggregate times S+c.
The full actual pre-reward jump energy is also linear:

    E^g int_S^T1 Gamma_(Q^g)U_j(t,Z_t)dt
      =E^g|U_j(T1,Z_T1)-I|^2-E^g|U_j(S,Z_S)-I|^2
      <=C d_j.                                                   (NLA18)

Here Gamma is the COMPLETE new row's jump-square density.
The process is globally bounded and harmonic, so localization
and bounded-martingale square identities justify the equality.
No ordinary absolute centered curvature estimate for U_j
is asserted.

## NLA6. Actual receiving, maximal, and pure-recent fidelity

At each actual constant-reset time R_k<=T1, optional conditioning
in NLA16 gives

    E^g sum_(R_k<=T1)|U_j(R_k,Z_Rk)-I|
       =E^g[N_T1|Y_j-I|]<=C d_j.                                 (NLA19)

Compensation turns its left side into the full literal receiving
integral

    E^g int_S^T1 a_* int eta(y)|U_j(t,X_t,y)-I|dy dt.

There is no receiver restriction and no source-time derivative.
The original observed birth coordinate S remains available.

For a maximal statement, E_t=|U_j(t,Z_t)-I| is a nonnegative
martingale before T1. Put
Z_t=E[(1+N_H)|Y_j-I| | F_t]. Then
Z_t>=(1+N_t)E_t. At the first E_t crossing of u, optional
sampling and the count compensator show

    E[(1+N_H)1_(sup_(S<=t<=T1)E_t>u)]
                 <=C min(1,d_j/u),    0<u<=1.                    (NLA20)

Thus counted p-th sup fidelity is O(d_j) for every p>1,
whereas the general absolute-sup bound is only
O(d_j[1+log_+(1/d_j)]). No linear absolute maximal estimate
is claimed.

The stronger integrated ABSOLUTE recent estimate does not use
that maximum. For 0<h<=1, use the actual seeded recent weight

    L_h(c)=exp(-c/h)
       +(a_*h)^(-1)sum_(S<R_k<=S+c)exp[-(S+c-R_k)/h],
    0<=c<=A,     S+A<=T1.                                        (NLA21)

It represents the pure recent family in RPI/BSC, including its
initial seed, all later physical jumps, and all true receivers.
The unseeded version is obtained by deleting the first term.
No recent timestamp need be added to the observation.

Each L_h(c) is F_(S+c)-measurable. Hence NLA16 and Tonelli give
the EXACT adapted-weight identity

    E int_0^A L_h(c)|U_j(S+c,Z_(S+c))-I|dc
       =E[|Y_j-I| int_0^A L_h(c)dc]
       <=E[|Y_j-I|(h+N_H/a_*)]
       <=C d_j,                    EVERY 0<h<=1.                  (NLA22)

Both absolute and squared live-field errors are therefore
linear uniformly in the source age. There is no logarithm
and no factor 1/h. The point is that the same harmonic field
is the conditional expectation of ONE fixed future reward.

More generally NLA22 works for every nonnegative adapted
weight whose time integral is bounded pathwise by C(1+N_H).
It does not claim that instantaneous jump work enjoys the
same bound: Gamma U_j is not the conditional expectation
of this fixed terminal near-bit error.

One may also prove a counted ordinary bracket bound without
confusing it with an h-uniform instantaneous bound. The product
formula for N_t(U_j-I)^2 gives

    E[N_T1(U_j(T1)-I)^2]
      =E int_S^T1 N_t Gamma_(Q^g)U_j dt
        +E int_S^T1 a_*int eta(y)(U_j(t,X_t,y)-I)^2dy dt.

Both right terms are nonnegative and the left is <=C d_j
by NLA16--17. This is a same-natural-law count estimate.

## NLA7. Why the original fine decoder is still available

Let P be any actual ordinary or recent observation law on the
same physical strip, with I and U_j as above, and let

    B_I(P)=inf_b E_P|I-b(O)|^2,
    C_U(P)=inf_b E_P|U_j-b(O)|^2=E_P Var(U_j|O).

Using each conditional mean as a candidate for the other gives

    C_U(P)<=2B_I(P)+2E_P|U_j-I|^2,
    B_I(P)<=2C_U(P)+2E_P|U_j-I|^2.                                (NLA23)

These are homogeneous finite-measure estimates; no small fiber
mass is divided out.

The native sharp small-exponent spatial modulus belongs to
theta_j/the original W decoder. It is NOT transferred to U_j.
If a same-prior immutable fine budget is proved using that
decoder (for example RPI18 on its fixed source age), NLA22
pays the extra squared term in NLA23 after integrating physical
ages/horizons. Its logarithmic-scale integral over
z<=c_*/alpha is at most C d_j/alpha, hence bounded after the
prescribed fixed-alpha classical passage. The same comparison
preserves a positive coarse face when its immutable face has
a fixed lower bound and the ordinary initial U_j error tends
to zero.

Thus this construction supplies the classical pre-reward
harmonic field and the linear same-law recent fidelity needed
to formulate a TRUE conditional-variance current. It does not
supply the missing sign of that current. In particular no
unsigned J term is inserted: NLA15 has zero generator before
the reward, while its full jump squares must still remain
inside the exact same-field/current identity.

## NLA8. Exact remaining obligations

The natural all-mark row and U_j are classical only at fixed j;
their derivative norms need not be uniform. All estimates
claimed uniform in j above arise from exact path, folded,
receiving, or conditional-expectation identities.

The proposed true-variance ledger must still retain:

- the complete physical jump square with the exact U_j increment;
- the actual copy square and physical/current sign;
- the full recent birth-minus-death source divided by h;
- the same observation prior and all true exit receivers.

A new source/transport estimate is still necessary. NLA neither
signs that source nor derives an observed trace from latent
near-bit fidelity. It provides an exact natural harmonic
adjoint that avoids the unrelated Bellman alpha-exponent loss
and the avoidable absolute-supremum logarithm.
