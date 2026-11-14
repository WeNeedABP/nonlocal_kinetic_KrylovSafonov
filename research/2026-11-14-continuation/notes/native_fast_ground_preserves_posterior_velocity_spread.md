# Native fast-ground posterior spread through actual last-jump cohorts

Date: 2026-11-14 UTC. Author: /root/independent_route.
Abbreviation: **FGP**, version 1.
Status: proved auxiliary candidate; independent exact-hash audit requested.
The proof uses actual natural-law chronology. It gives a positive-blur
posterior spread estimate for the native fast velocity ground. It does
not prove the target, unblurred spatial occupation regularity, or a new
instantaneous source-field trace.

## FGP1. Scope, sources, and statement

Exact inputs already read:

- SPV, notes/stable_spatial_observation_has_uniform_posterior_velocity_spread.md,
  a65d5e874a3511d4ceb96be96a482a99716c3874; independent audit
  4493f306430e4c8eee89d913cd1e836adc030c7d.
- SGP, notes/slow_velocity_ground_preserves_posterior_spread.md,
  0ebcababf92b1775e1260ba722097fb8e8b67898; independent audit
  ef9073aeecf6426ff6e7cd6e6fb2c32d72a4b156.
- PTC, research/2026-10-28-continuation/
  source_power_terminal_projection_concentration.md,
  b2e48bd3e2adf15c23fc469d1f9b6860b004ccca; audit
  e186a2682c2534d91c2c9efce5d7206a1a6d5408.
- NLA v2, research/2026-11-13-continuation/notes/
  natural_law_classical_reward_adjoint_and_linear_recent_fidelity.md,
  a0b78dd9cf86ae5c47327a3028c7754b878fd8e9.
- NGB, the same directory/natural_bellman_envelope_and_linear_recent_fidelity.md,
  2c07b3240b5265ba83bfe59e03f373e114d57ef8.

The native ground is

    g(v)=<v>^(-p),     p=d+sigma,     0<sigma<2.             (FGP1)

A fixed positive normalizing constant in g has no effect below.
Let q(t,x,v,w) be an original increment-even row with the structural
stable bounds lambda<=q<=Lambda. For immediate native application take
exactly an all-mark smooth classical q_j from NLA, at its fixed
classical index; no constant below depends on individual derivatives.
The argument also applies to an existing conservative history-dependent
natural law with the stated characteristics and its finite-channel
interlacing retained on the history space.

Write nu(dw)=|w|^(-d-sigma)dw. The natural velocity generator is

    L^g phi(v)=b^g.grad phi(v)
      +int [phi(v+w)-phi(v)-1_(|w|<=1)w.grad phi(v)]
                   q(w)g(v+w)/g(v) nu(dw),

    b^g=int_(|w|<=1) w q(w)[g(v+w)/g(v)-1]nu(dw).           (FGP2)

The drift is part of the definition. Its integral is absolutely
convergent. Equivalently, use symmetric paired truncations of
int q(w)g(v+w)/g(v)[phi(v+w)-phi(v)]nu(dw).
Position satisfies X'=V.

Fix 0<h<=min(t-s_0,1), rho=h^(1/sigma), ell=c h rho, with c>=c_0>0,
and a free horizon 0<=tau<=C_*h. Let Z have the unit isotropic
sigma-stable density k and be independent of the whole actual law.
Observe

    Y=X_t+tau V_t+ell Z.                                  (FGP3)

For the natural-law joint distribution write p(y)dy pi_y(dv).
There are structural C and eta>0 such that

    sup_(|e|=1,b in R) pi_y{|e.v-b|<epsilon rho}
                         <=C epsilon^eta,  0<epsilon<=1, (FGP4)

for every output y, using the positive-kernel version of the posterior.
Constants may depend on c_0,C_*,d,sigma,lambda,Lambda, but not on an
upper bound for c, initial phase positions or velocities, q_j
derivatives, or the observation y. Arbitrary mixing or conditioning
by information available at t-h is permitted.

If beta>0 is the small-natural conditional PTC exponent proved below,
one possible exponent is

    eta=beta sigma/[sigma+beta(1+sigma)].                 (FGP5)

The same estimate holds for the ORIGINAL-law endpoint-ground joint
measure E[g(V_t)1_(Y in dy,V_t in dv)] on a bounded time horizon,
including the exact native first-product-source family. Its proof
uses a bounded positive Feynman--Kac factor, so native linear error
budgets retain their power one. See FGP8 for the precise scope.

## FGP2. Small-natural and large-natural channels

Put beta_v(w)=g(v+w)/g(v). Uniformly in v and |w|<=1,

    c<=beta_v(w)<=C,     |beta_v(w)-1|<=C|w|.              (FGP6)

These follow from the bounded logarithmic gradient of g. Split the
actual natural generator into its |w|<=1 part, including b^g, and the
finite |w|>1 channel. The latter sends v to u with intensity

    J(t,x,v,du)
      =q(t,x,v,u-v) g(u)/g(v)
                  |u-v|^(-p)1_(|u-v|>1)du.               (FGP7)

Its total rate is uniformly bounded:

    kappa(t,x,v)=int J(t,x,v,du)<=K.                      (FGP8)

Indeed, put l(w)=1_(|w|>1)|w|^(-p). For |v| bounded the
convolution int g(u)l(u-v)du is bounded. For |v| large split into
|u|>=|v|/2 and |u-v|>=|v|/2, which cover the whole domain.
On the first set g(u)<=C g(v) and int l<infinity; on the second,
l(u-v)<=C g(v) and int g<infinity. Thus g*l<=C g.
There is no discarded tail in FGP7--8.

The same small paired derivative argument and large convolution
bound give

    |V_g|=|L_q g/g|<=C.                                  (FGP9)

This also verifies directly the bounded potential used in NLA.

### Conditional slab estimate for the small-natural law

Let the small-natural process run for an age a<=1. A jump change of
measure removes the multiplier beta_v(w) for |w|<=1. The canonical
drift in FGP2 is exactly the compensator drift required by this
change. In the resulting law the small jump row is the original
increment-even q(w)1_(|w|<=1) and its symmetric-truncation drift is
zero. No separate bounded drift has been left over.

For any fixed r>1 the likelihood has conditional r-th moment at most
exp(C_r a). The elementary exponential-martingale estimate is based on

    int_(|w|<=1) [beta_v(w)^r-1-r(beta_v(w)-1)]q(w)nu(dw)
       <=C_r int_(|w|<=1)|w|^2 nu(dw)<=C_r.               (FGP10)

The analogous inverse estimate is valid because beta_v is bounded
above and below. Localization and these moment bounds give true
finite-window likelihood martingales. This argument can be applied
to the existing small-natural law itself, so it does not require
selection of a different solution to a rough martingale problem.

PTC applies to the even small-jump law with the same local scale,
up to a harmless exp(Ca) factor. To see this directly, add an
independent symmetric compound Poisson velocity process with row
lambda nu1_(|w|>1). The sum has an actual full increment-even
stable-comparable predictable row; its small coefficient may depend
on the latent original process, which is allowed by PTC. On the
independent event of no added jump the sum equals the small process.
Hence its slab probability dominates exp(-Ca) times the original
small-process slab probability. PTC and then likelihood Hölder give

    sup_(e,b) P_small^g{|e.V_(s+a)-b|<r | F_s}
       <=C min(1,(r/a^(1/sigma))^beta),                   (FGP11)

with a structural beta>0. For example take one fixed likelihood
exponent r=2 and half an inherited PTC exponent. This use of Hölder
only proves an UNCOLORED concentration exponent. It is never used
to transfer the native bit error or its alpha power.

## FGP3. Normalized kernel and velocity-increment cutoffs

For a shorter age a=u h, 0<u<=1, set s=t-a. Along a small-natural
continuation define

    M_r=ell^(-1)[X_r-X_s-(r-s)V_s
                          +(t+tau-r)(V_r-V_s)],  s<=r<=t.
                                                               (FGP12)

M_s=0 and transport cancels exactly. A physical jump w=rho z
changes M by B_r z, where

    B_r=(t+tau-r)/(c h),     0<=B_r<=(1+C_*)/c_0.

The generator acts on M with the canonical drift already included
in its symmetric paired formula. Let U=V_s. For every numerical
z_0 and each 0<R<=1, choose a fixed smooth cutoff chi_R(v-U)
which is zero when |v-U|<=Rrho/2 and one when |v-U|>=Rrho.
Then the small-natural generator satisfies

    |L_small^g k(z_0-M)|<=C h^(-1) k(z_0-M),

    |L_small^g[chi(M)k(z_0-M)]|
                                      <=C h^(-1)k(z_0-M),

    |L_small^g[chi_R(V-U)k(z_0-M)]|
                                 <=C h^(-1)R^(-sigma)k(z_0-M).
                                                               (FGP13)

Here chi is a fixed cutoff zero near zero and one on |M|>=1.
The generator on joint variables includes their simultaneous jump.

For clarity, the third bound follows by scaling w=rho z and
splitting at |z|=R and 1. On |z|<=R, the original even principal
part has a paired second difference bounded by
C R^(-2)|z|^2 k(z_0-M). The multiplier error beta_v(rho z)-1
is bounded by C rho|z| and multiplies a first difference bounded
by C R^(-1)|z|k(z_0-M). Thus its integral is also at most
C R^(-sigma)k(z_0-M). On R<|z|<=1 the sending and receiving
terms are bounded using finite shifts of k. On |z|>1 use

    int_(|z|>1) k(z_0-M-Bz)|z|^(-d-sigma)dz
                                      <=C k(z_0-M)

uniformly for 0<=B<=(1+C_*)/c_0. This is the full stable-tail
convolution estimate in SPV, with its bounded scalar dilation.
The physical restriction |w|<=1 only removes a positive part of
these absolute majorants. The factor rho^(-sigma)=h^(-1)
gives FGP13. The first two bounds use the same proof with R=1.
In particular, inserting a separate drift estimate proportional to
rho^(-1) would be incorrect: the canonical drift has already
cancelled the compensator and belongs inside the paired calculation.

Conditional Dynkin and Gronwall now imply

    e^(-Cu)k(z_0)<=E_small^g[k(z_0-M_t)|F_s]
                                      <=e^(Cu)k(z_0),

    E_small^g[k(z_0-M_t)1_(|M_t|>=1)|F_s]
                                      <=C u k(z_0),

    E_small^g[k(z_0-M_t)1_(|V_t-U|>=Rrho)|F_s]
                                 <=C u R^(-sigma)k(z_0).
                                                               (FGP14)

All constants are uniform in z_0 and U. The initial values of both
cutoff products are zero. Localized Dynkin passes to the actual
law by FGP13 and the finite time interval, as in SPV.

On |M_t|<1 the likelihood k(z_0-M_t) is at most Ck(z_0).
Combining the second bound in FGP14 with FGP11 gives the
small-natural posterior estimate, for any such age u h,

    posterior slab mass
       <=C[epsilon^beta u^(-beta/sigma)+u].               (FGP15)

This estimate is uniform in the state/history at the beginning of
the interval. It therefore survives arbitrary positive mixing of
those histories. It also survives any positive terminal path
weight lying between e^(-K) and e^K.

## FGP4. Every genuine large-jump receiver has relative slab spread

Here is the additional fact which makes the fast ground possible.
Fix an actual pre-jump state (x,v), an age 0<=a<=h, and the terminal
observation center that would result from a receiver u moving
freely for age a:

    x+(a+tau)u.

For any output y, define the finite receiving measure

    R_y(du)=g(u)|u-v|^(-p)1_(|u-v|>1)
                  k((y-x-(a+tau)u)/ell)du.               (FGP16)

Then, uniformly in all displayed parameters,

    R_y{|e.u-b|<epsilon rho}
                       <=C epsilon R_y(R^d).            (FGP17)

Multiplication by the actual q(t,x,v,u-v), or division by g(v),
changes only the structural constant, by the two-sided row bounds.

Proof. Fix e and write u=u_perp+r e. Along this line the support
|u-v|>1 is the complement of a possibly empty closed interval.
At every supported point r, choose the direction along the line
which moves away from e.v. The segment of length rho in that
direction stays supported. Along the segment:

- g varies by a bounded factor because its logarithmic derivative
  is bounded and rho<=1;
- |u-v|^(-p) varies by a bounded factor because |u-v|>1 and the
  displacement is at most rho<=1;
- k varies by a bounded factor because
  (a+tau)rho/ell<=(1+C_*)/c_0.

Consequently the density at r is at most C/rho times the integral
of the same line density over its whole support. Integrating this
pointwise bound over an interval of length 2epsilon rho and then
integrating over u_perp proves FGP17. The argument remains valid
when a+tau=0, and it does not assume any regularity of q.

This is a relative bound for the genuine receiving density. A
generic terminal fast-ground multiplication of a frozen prior
does not have this property; the explicit large-jump receiver
and its exterior-ball support are being used.

## FGP5. Arbitrarily young last-jump cohorts

Consider a genuine large jump at time s=t-a, with age a=u h.
For the moment continue its receiver by the unkilled small-natural
law. Integrate the conditional estimates of FGP14 against its
actual receiving measure FGP7. For each receiver U put

    z_U=(y-x-(a+tau)U)/ell.

On |V_t-U|<Rrho, a terminal epsilon-rho slab for V_t implies
that U belongs to the enlarged (epsilon+R)-rho slab. The first
and third estimates in FGP14 therefore give, using FGP17,

    posterior slab mass
             <=C[epsilon+R+u R^(-sigma)],  0<R<=1.       (FGP18)

The denominator is bounded below by e^(-Cu) times the receiving
likelihood integral. No good-M event is needed for this argument:
the first bound in FGP14 is applied separately for every U, and
the weighted velocity-increment cutoff pays its complement.
In particular FGP18 remains useful when the last jump is
arbitrarily close to the observation time.

Fix a splitting age u_* in (0,1]. For all cohorts with u<=u_*,
choose R=u_*^(1/(1+sigma)). Their error is at most

    C[epsilon+u_*^(1/(1+sigma))].                        (FGP19)

For cohorts with u>=u_*, apply FGP15 only on their FINAL age
u_*h, retaining the earlier path as the starting history. Their
error is at most

    C[epsilon^beta u_*^(-beta/sigma)+u_*].                (FGP20)

Taking

    u_*=epsilon^[beta sigma(1+sigma)/
                                  (sigma+beta(1+sigma))]

balances FGP19--20 and gives the exponent FGP5. The PTC scale
condition epsilon u_*^(-1/sigma)<=1 holds automatically.
Thus one uniform estimate covers every possible last-jump age.

## FGP6. Actual last-event chronology

The actual large channel has rate kappa<=K. Removing it leaves
the small-natural law of FGP2. Let S_(r,t) denote the small-law
transition killed at the large-channel hazard:

    S_(r,t)Phi
       =E_small^g[exp(-int_r^t kappa(s,Z_s)ds)Phi(Z_t)].

For t-r<=h<=1 the path multiplier lies between e^(-K) and 1.
Consequently every relative posterior bound in FGP15 and
FGP18--20 survives this killed continuation.

The exact finite-rate last-event expansion is

    mu P^g_(t-h,t)
      =mu S_(t-h,t)
          +int_(t-h)^t mu P^g_(t-h,s) J_s S_(s,t)ds.      (FGP21)

It is an equality of positive measures. In the native smooth
case it follows directly by finite-channel interlacing or the
variation-of-constants formula. On history space the same
identity retains the whole actual pre-mark history. It is not
obtained by treating the random last-jump time as a stopping
time or by directly compensating a future-selected event.

The first term is a no-large-jump cohort of age h. Apply FGP15
on its final age u_*h. Every integrand is an actual large-jump
receiving cohort followed by killed-small continuation, so
FGP19--20 apply to it. All estimates have one common constant
and are relative to each cohort's own observation density.
They therefore add under the positive integral FGP21. This
proves FGP4 for the full natural law, retaining every later
large jump and allowing arbitrary initial distributions at t-h.

The argument uses no velocity moment, phase density, spatial
regularity of the row, or control of its oscillation in w.

## FGP7. Posterior consequences at the native ground

Exactly as in SPV, FGP4 gives, pointwise in y:

1. For 0<alpha<eta, the truncated inverse-power pair energy is
   bounded by 1+C alpha/(eta-alpha) after scaling by rho.
2. Every unit direction has bounded-scale dispersion:

       inf_b int min(1,|e.v-b|^2/rho^2)pi_y(dv)>=c.

3. Whenever the posterior covariance is finite,

       Cov_(pi_y)(V)>=c rho^2 I.

4. These pointwise inequalities can be multiplied by any
   nonnegative measurable function of y and integrated,
   including p(y)^gamma for any finite gamma>=1 for which
   the displayed integral exists.

The covariance assertion has a separate moment hypothesis.
The proof does not create a finite second moment, and in
particular makes no blanket such claim for the native ground
when d=1 and sigma<=1/2.

Countable dense open slabs give a jointly measurable posterior
version for the supremum in FGP4. The proof first fixes y,e,b,
and all its constants are uniform; no observation-dependent
selection has been inserted into an earlier conditional law.

## FGP8. Exact native transfer and what remains open

Let an original q-law start from any finite positive source
measure mu at time s_0. Put a_0=int g(v)mu(dx,dv), and start
the natural law from g mu/a_0. The exact ground transformation is

    a_0 dP^g
      =g(V_t)exp[-int_(s_0)^t V_g(r,Z_r)dr]dP^q_mu.       (FGP22)

Thus the ORIGINAL endpoint-ground law g(V_t)dP^q_mu is a_0
times the natural law with terminal path weight
exp[int V_g], lying between e^(-CH) and e^(CH) on a fixed
horizon H. The relative posterior estimate FGP4 survives
with the constant multiplied by at most e^(2CH).

For the exact NLA/NGB first-product-source family, retain its
observed birth time S and immutable bit I. Its full continuation
is unstopped; no conditioning on later survival is imposed.
When S<=T_0 and t>=T_0+h, apply the theorem on each source
fiber, or simply condition its natural continuation at t-h.
Positive mixing over S,X,I preserves the estimate. The
initial transformed velocity is the native eta=r_0 g/a_0,
exactly as in NLA; it has not been replaced by a slow ground.

Every nonnegative native error integral already bounded by
C alpha+o_j(1) stays of this order under the bounded factor
in FGP22. The likelihood Hölder step FGP10--11 was confined
to an uncolored slab exponent and is not applied to these
error integrals. No alpha-power loss is incurred.

There is still a positive spatial blur ell=c h^(1+1/sigma).
The lower covariance scale is h^(2/sigma), which must be
retained in any tensor or entropy application. This theorem
does not transfer a field value from X_t to its blurred or
ballistic observation, does not identify an instantaneous
product-source value with a genuine descendant value, and
does not pay the remaining IRA terminal-ground source loss.
It also does not assert spread after an arbitrary future
selection, an unbounded terminal tilt, or killing with an
unbounded hazard. Those changes are outside FGP21--22.

## FGP9. Provenance and audit focus

The last-large-jump decomposition and line receiving lemma
were developed by /root/independent_route. During development
/root/repo_setup independently reconstructed the small-natural
canonical generator estimate, the independent compound-Poisson
proof of truncated PTC, the likelihood exponent transfer, and
the young/old cohort optimization. This is shared derivation
provenance, not an independent exact-file audit.

An audit should in particular check the full-tail bounds in
FGP8 and FGP13, the outward line segment at the exterior-ball
boundary in FGP17, the weighted increment cutoff in FGP18,
the positive last-event formula FGP21, and the bounded native
Feynman--Kac conversion FGP22. None of these steps may be
replaced by a frozen-prior information argument.
