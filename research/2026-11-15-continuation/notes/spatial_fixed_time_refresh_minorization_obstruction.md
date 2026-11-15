# A native deterministic-time obstruction to finite-refresh minorization

Date: 2026-11-15 UTC. Author: /root/spatial_trace.
Abbreviation: **TFO**, version 1.1 (historical provenance reconciled).
Status: scoped structural counterexample; independent audit requested.
This does not refute time-integrated label communication or the target.

The next possible transfer of BFP would compare an actual finite-refresh
block with an independent ballistic product experiment. At an unblurred
deterministic terminal time, any comparison supplying a positive spatial
Lebesgue component is false under the original even stable row hypotheses
alone. The obstruction is a genuine full-tail kinetic law from product
births, not an arbitrary displacement perturbation or a projected process.

The proof extends the inherited RVP law to its common terminal T. Its
seemingly singular h^(-1) stochastic integral is legitimate there because
the transformed PHYSICAL jump characteristics are uniformly stable.
An absolutely continuous mixture of birth times converts the inherited
ordinary-time outgoing carrier into a spatial null carrier at that one
deterministic time. Every selected positive subpopulation still has this
support, including any subpopulation selected through finitely many
marked refresh histories.

Historical reconciliation: the focal terminal extension and failure of
generic terminal spatial smoothing were already established in FTS on
3 November, including smooth full-phase initial densities. TFO is its
product-source/absolutely-continuous-birth version, with an explicit
finite-refresh-minorization interface. Its birth-clock sampling allows
the terminal T to be fixed without selecting a good internal marginal
time. The terminal mechanism itself is not a new discovery.

## 1. The precise proposed native comparison that fails

Consider one-dimensional actual kinetic laws with

    dX_t=V_t dt,
    jump intensity q(t,X_(t-),V_(t-),w)|w|^(-1-sigma)dw dt,
    lambda_0<=q<=Lambda_0,       q(t,x,v,w)=q(t,x,v,-w),
    0<sigma<2,

zero symmetric-truncation velocity drift and no continuous velocity
martingale. Source times s range over an old compact interval [a,b] with
b<T. At each birth the source is the full product

    Uniform([0,P))(dx) r(v)dv,                            (TFO1)

where r is any probability density, including the native Student receiver.
Use a finite nonzero absolutely continuous birth measure beta(s)ds.
Let M_T be the resulting accumulated population at T, with all later
original jumps retained.

The following uniform comparison is FALSE: every such law has a nonzero
positive terminal subpopulation 0<=nu_T<=M_T whose spatial projection
has a nonzero absolutely continuous component. In particular it is false
that one can always obtain

    (pi_x)#nu_T >= c 1_O(x)dx                            (TFO2)

for some c>0 and a nonempty open interval O by selecting a finite-refresh
event. TFO2 is a necessary consequence of many exact-output Doeblin or
positive-density minorization arguments. The counterexample actually
makes the ENTIRE terminal spatial measure singular.

This statement is about unblurred output at one time. It does not assert
the failure of a Gaussian-blurred comparison, occupation-density bound,
or time-integrated same-label estimate.

## 2. Inherited real law and common original kinetic row

RLO supplies, for a fixed admissible structural tuple, a real cadlag law
Y with Y_0=U uniform on [0,P), an original-even stable-comparable periodic
row khat(y,j), and a periodic Borel Lebesgue-null set B such that

    integral_0^L 1_(B^c)(Y_r)dr=0 almost surely
                                      for every finite L. (TFO3)

The full jump characteristics are khat(Y_(r-),j)|j|^(-1-sigma)dj dr;
there is zero symmetric-truncation drift and no continuous martingale.
These are the actual real jumps, not merely a circle process whose
winding increments have been omitted.

Let S with density proportional to beta be independent of Y and V_*;
let V_* independently have density r. Conditional on S=s, set

    h(t)=T-t,       h_s=T-s,
    K_s=-floor((U-h_s V_*)/P),
    X_s=(U-h_s V_*) mod P,
    q_s(t)=integral_s^t h(u)^sigma du.

Then (X_s,V_*) has exactly the product law TFO1. For t<T define the
unchanged RVP process

    V_t=V_*+integral_s^t h(u)^(-1)dY_(q_s(u)),
    X_t=Y_(q_s(t))+P K_s-h(t)V_t.                        (TFO4)

On every compact subinterval ending before T, RVP proves that this is
an actual kinetic law with ONE common pointwise row for every cohort:

    q_kin(t,x,v,w)=khat(x+h(t)v,h(t)w).                   (TFO5)

Its original increment is w; its full evenness and lambda_0/Lambda_0
bounds are unchanged. The independent initial enlargement and the
birth-measurable periodic shift K_s are exactly those already justified
in RVP. No future-dependent replacement of q is made.

## 3. The unbounded deterministic integrand is legal up to T

The extension can be checked directly from the actual transformed marks.
At physical time u<T, a real Y jump j corresponds to w=j/h(u), and
q_s'(u)=h(u)^sigma. Thus

    q_s'(u) khat(Y_(q_s(u)-),j)|j|^(-1-sigma)dj
       =khat(Y_(q_s(u)-),h(u)w)|w|^(-1-sigma)dw.
                                                               (TFO6)

In particular the expected number of transformed PHYSICAL large marks
|w|>1 on [s,T) is at most

    Lambda_0 (T-s) integral_(|w|>1)|w|^(-1-sigma)dw
                                                         <infinity.

There are almost surely only finitely many such marks; their actual
finite sizes may have no first moment, which is harmless here.

For the transformed small marks, the compensated martingale has quadratic
mean bounded by

    Lambda_0 (T-s)
           integral_(|w|<=1)|w|^2 |w|^(-1-sigma)dw
                                                         <infinity.

It therefore converges almost surely and in L^2 as t increases to T.
The changing real-Y truncation |j|<=h(u) produces no compensating drift:
on each finite symmetric annulus the integral of
j khat(Y_(q_s(u)-),j)|j|^(-1-sigma) is zero by original increment evenness.
These two actual jump pieces define the stochastic integral in TFO4
on the closed interval, with a finite left limit V_(T-). Put V_T=V_(T-).
No artificial damping, removed tail, or first-moment assumption appears.

The path V is cadlag on the closed interval after this definition and
is therefore bounded on each realized compact time interval. Since
dX_t=V_t dt for t<T,

    X_T:=X_s+integral_s^T V_t dt

exists and X is continuous at T. In particular h(t)V_t tends to zero.
Taking the left limit in TFO4 gives

    X_T=Y_(q_s(T)-)+P K_s,
    q_s(T)=h_s^(sigma+1)/(sigma+1).                      (TFO7)

The bounded compactly supported kinetic test identities extend to T by
localization and dominated convergence; their generator bounds use the
same full stable upper row. Equivalently the preceding construction
already identifies the complete local jump characteristics on [s,T].
Assign any allowed even row at the single time T, which has zero
dt measure. If a process after T is wanted, append an independent
constant-row stable velocity process and its kinetic position integral.
This extends the coefficient and law without altering the terminal value.

## 4. The source-time integral lands on a spatial null carrier

The function

    s -> q_s(T)=(T-s)^(sigma+1)/(sigma+1)

is continuously differentiable and strictly decreasing on [a,b], with
absolute derivative (T-s)^sigma bounded above and below by positive
constants because b<T. Therefore the pushforward of beta(s)ds is
absolutely continuous with respect to ordinary internal time dr.

For almost every realized Y path, TFO3 says Y_r belongs to B for
Lebesgue-almost every r in the relevant compact interval. A cadlag path
has only countably many jump times there, so also

    Y_(r-)=Y_r in B for Lebesgue-almost every such r.

The change of source-time variable and nonnegative Fubini give

    Y_(q_S(T)-) in B almost surely.

Since B is periodic, TFO7 now proves the exact full-mass assertion

    X_T in B almost surely,
    (pi_x)#M_T(B^c)=0.                                  (TFO8)

Lebesgue measure of B is zero. Consequently the complete terminal spatial
measure is singular and so is every positive submeasure dominated by it.
This refutes even the weak positive-component version of TFO2.

The source-time mixture is essential to this elementary deduction:
RLO's ordinary-time support alone need not identify its marginal at an
arbitrarily selected single internal time. The actual birth integral
provides exactly the required absolutely continuous time sampling. No
unsupported deterministic-time marginal assertion about Y is used.

## 5. Finite refresh splitting does not evade the support statement

The original row genuinely permits finite even refresh splitting.
For example fix R>0 and a bounded probability density rho_R supported
in [-R,R]. The velocity-jump density

    b_R(v,w)=c_R 1_(|v|<=R)
                      [rho_R(v+w)+rho_R(v-w)]           (TFO9)

is even in w and has total rate 2c_R 1_(|v|<=R). Its support in w is
contained in [-2R,2R]. Taking

    2c_R ||rho_R||_infinity
                    <= lambda_0 (2R)^(-1-sigma)

ensures b_R(v,w)<=q_kin(t,x,v,w)|w|^(-1-sigma) for every w!=0.
Thus it is an actual finite summand of the original jump kernel; the
residual is still nonnegative and even. The first branch refreshes the
new velocity to rho_R, while its companion reflects that receiving
velocity about the sender. Both branches remain in the original law.

One can mark those branches by thinning the actual jumps with auxiliary
uniform variables; this changes no original path or marginal law.
Any event described using finitely many such marks, their times, and
the original residual path defines a positive subpopulation dominated
by M_T. If it has positive mass, TFO8 still places all its terminal
positions in B. It therefore cannot satisfy TFO2.

No independence of the residual path from a refreshed velocity is being
asserted. That is precisely the dependence an exact finite-block
comparison must retain. The support conclusion is stronger than an
estimate based only on martingale displacement: regardless of how small
the displacement errors are in a chosen block, the actual final measure
has no positive Lebesgue component.

## 6. Honest boundary of the obstruction

TFO is a genuine original-row counterexample to a deterministic-time
spatial density/minorization inference from product births and finitely
many refreshes. It uses the same full stable tails and original increment
evenness as the proposed generic inference. A positive terminal endpoint
ground or a selected nonnegative finite path weight preserves the support
statement whenever its measure is defined.

It is NOT a classical-solution counterexample to the target. RLO/RVP are
not equipped with the synchronized classical Bellman field and the
opposite-anchor sharp-failure package. It is also NOT a counterexample
to QPF: that theorem uses an entire old-source interval with t_1<T,
and pays compatibility of one immutable label across physical times.
An isolated terminal spatial singularity has zero occupation-time mass.

The viable native transfer obligation must therefore keep physical-time
integration or the exact synchronized field. One concrete candidate is
a positive lower bound for the time-integrated risk of one common spatial
decoder, rather than a deterministic-time Lebesgue minorization. Another
is a paid comparison using two distinct outgoing horizons and the actual
source/martingale identities. TFO does not decide either statement.

## Exact dependencies and audit boundary

- RLO:
  `../../2026-11-03-evening/comm_real_line_nonkinetic_occupation_obstruction.md`,
  blob `26b7c0f7d7e7a2b22dad4939a4993b34905bcac7`.
- RVP:
  `../../2026-11-14-continuation/notes/real_line_singular_carrier_persists_from_full_product_sources.md`,
  blob `84fecb4a1221fbe7e15d40527bbe12e2fd4581a1`.
- Earlier focal terminal theorem FTS:
  `../../2026-11-03-evening/comm_focal_terminal_spatial_singularity.md`,
  blob `cfc07cc3f7c3f9502dc48a2ccc82f1123bc5bc0a`, subsequently read in full.
  Its terminal construction and general smoothing obstruction predate
  this note. The present finite-variation/small-martingale verification
  is an alternative endpoint proof for the product-birth extension.

All three exact sources were read. The absolutely continuous birth-clock
sampling and finite-refresh interface are the present extension of the
earlier focal obstruction. The older RLO singular-law
construction is an inherited checked input, not reconstructed in this
note. No conditional Markov projection or new classical PDE solution
is used.
