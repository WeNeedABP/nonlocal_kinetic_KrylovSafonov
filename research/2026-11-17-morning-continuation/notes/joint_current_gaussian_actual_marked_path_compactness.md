# Actual Gaussian cohorts have marked path limits with a retained predictable row

Date: 2026-11-17 UTC. Author: `/root/joint_current`.
Identifier: GPC27, version 1.
Status: complete auxiliary compactness candidate; independent audit requested.
This concerns limits of ACTUAL prelimit laws. It is not a superposition
theorem for arbitrary prescribed forward measures, and it does not turn
a history-dependent limiting row into a state-only martingale problem.

## 1. Input, original records, and conclusion

Fix D, 0<sigma<2, lambda,Lambda, a>0 and a finite horizon H. Let

    g(v)=g_max exp(-a|v|^2),
    eta(v)=g(v)^2/int g^2,
    nu(dw)=|w|^(-D-sigma)dw.

For each n take an ACTUAL conservative post-source law from GSN, with
its true original birth time S_n, birth position X_0^n, original bit I_n,
and independent fresh eta velocity V_0^n. Use elapsed time r in [0,H]
only to put these genuine cohorts on a common path space; their physical
time is ALWAYS S_n+r. Assume the source measures
`Law(S_n,X_0^n,I_n)` are tight, with S_n in one fixed compact birth strip.
No spatial moment or compact birth-position support is required.
Finite source masses can be normalized once and restored after taking
a convergent subsequence of their total masses.

The actual original multiplier along each path is predictable and obeys

    lambda<=q_n(r,w)=q_n(r,-w)<=Lambda.

For the native classical sequence it is the original common state row
evaluated at `(S_n+r,X_r^n,V_(r-)^n,w)`. Allowing a larger predictable
class in this compactness statement does not add an assumption on the
target. The natural jump compensator and canonical velocity drift are

    Q_n(r,dw)=q_n(r,w)g(V_(r-)+w)/g(V_(r-))nu(dw),
    b_small,n=int_(|w|<=1) w q_n(r,w)
                         [g(V_(r-)+w)/g(V_(r-))-1]nu(dw).  (GPC1)

There is no continuous velocity martingale, and `X_r=X_0+int_0^r V_u du`.
Keep the SAME genuine constant rate `a_* eta` reset channel of GSN.
Flag each such future reset by flipping U between {-1,1}, starting at
U_0=1. The original first birth at elapsed time zero is not reselected
or replaced by a future flagged event.

There is a subsequence whose joint source records and marked paths
converge in law, together with a retained row-control measure. The limit
has the following properties:

- Its initial law is the weak limit of the SAME birth-record laws,
  tensored with the same eta receiver. I is immutable and S remains
  the physical-time origin; no birth fiber is newly revealed to a decoder.
- X is continuous, V and U are cadlag, and X'=V in the integral sense.
- On an augmented canonical filtration it has an ACTUAL predictable
  multiplier q(r,w), still even and between lambda and Lambda, with
  precisely the full natural characteristics GPC1 and no continuous
  velocity martingale.
- Its flagged receiving point process has compensator
  `a_* dr eta(v')dv'`. Thus the reset receiver, rate, and full physical
  marks remain literal in the limiting path law.
- The original even row q in this conclusion may depend on retained
  history. A state-row projection is available for forward equations,
  but is distinguished from this actual pathwise compensator below.

All quantitative estimates are uniform in n, the true birth coordinates,
and any fixed classical coefficient derivative norms. Only the fixed
structural parameters and specified exponent margins enter them.

## 2. Full characteristic moments and both receiving tails

GEL6 supplies, at every deterministic elapsed age conditional on each
true birth record,

    sup_n sup_(r<=H) E exp(b|V_r^n|^2)<=C_(H,b),
                                            every b<2a.   (GPC2)

GSN/GLG separately supplies the maximal Gaussian estimate with every
exponent below a. GAC1 gives the full velocity drift m_n=L_(Q_n)V and
bracket matrix Gamma_n bounds. In particular for every fixed 1<p<2,

    sup_n sup_(r<=H) E[|m_n|^p+(tr Gamma_n)^p]<=C_p.  (GPC3)

To see this choose pa<b<2a in GPC2 and absorb the fixed polynomial
factors in GAC1/GSN20--21 into the strict exponential margin. Thus

    V_r^n=V_0^n+int_0^r m_n(u)du+M_r^n,
    E|M_r^n|^2=E int_0^r tr Gamma_n(u)du<infinity.   (GPC4)

The martingale compensates ALL velocity jumps. The large receiving
marks have finite first and second moments under the actual law;
the compensated small marks retain their true canonical drift.

For every 0<delta<=1,

    sup_n E int_0^H int_(|w|<=delta)|w|^2 Q_n(r,dw)dr
                                             <=C_H delta^(2-sigma). (GPC5)

Indeed the Gaussian ratio is at most exp(2a delta|V|) on this region,
and its endpoint expectation is uniformly bounded by GPC2. This is the
full positive small-jump bracket, not a signed cancellation estimate.

There are c,C>0 such that, for R>=2,

    sup_n E int_0^H int_(|w|>R)(1+|w|^2)Q_n(r,dw)dr
                                                  <=C_H exp(-cR^2). (GPC6)

For |V|<=R/2, the receiving ground satisfies
`g(V+w)<=C exp(-a|w|^2/4)`, and its sender reciprocal is paid by the
critical endpoint moment. For |V|>R/2 use the full bracket bound from
GAC, then GPC2 at some b>a to pay its tail; polynomial factors are
absorbed in the exponential margin. The analogous total large-mark
rate uses `int_(|w|>R)nu(dw)=C R^(-sigma)` and the same split. This
proves GPC6 without clipping an exit overshoot or a receiving velocity.

For a bounded Cb2 phase test phi, Gaussian conjugation gives

    |L_(Q_n)phi(x,v)|<=C_phi exp(a|v|^2).

Consequently its physical generator, including `v.grad_x phi`, has a
uniform Lp spacetime bound for some p>1 (indeed for every fixed p<2,
with an appropriate exponential margin). The same is true after the
finite flag correction below. This is the uniform integrability used
in the martingale passage, in addition to mere path tightness.

Bare tightness can also be obtained using the critical reciprocal
moment and truncated characteristics. GEL is not claimed necessary
for that weaker assertion; GPC2 gives a convenient simultaneous
full-velocity estimate, generator uniform integrability, and tail control.

## 3. Tight paths, including stopping-time increments

For a stopping time tau<=H and 0<h<=1, the random spacetime interval
`[tau,(tau+h) wedge H]` has measure at most h on EACH path. Holder
on probability times Lebesgue measure and GPC3 imply

    E int_tau^((tau+h) wedge H)|m_n|dr<=C h^(1-1/p),
    E int_tau^((tau+h) wedge H)tr Gamma_n dr
                                             <=C h^(1-1/p). (GPC7)

This does not substitute a deterministic-time moment bound directly
inside a randomly selected interval. The full martingale isometry in
GPC4 now gives

    E|M_((tau+h) wedge H)^n-M_tau^n|^2
                                             <=C h^(1-1/p).

The corresponding increment of V tends uniformly to zero in probability.
For U the chance of a flagged jump in that interval is at most a_*h by
its actual constant compensator. These bounds hold for stopping times
in the full original filtration, including all original source records.

The maximal Gaussian velocity bound gives compact containment. Initial
position tightness and `|X_r-X_0|<=H sup|V|` give the same for X; moreover
`|X_{r+h}-X_r|<=h sup|V|` gives tightness in the continuous-path topology.
The stopping-time tightness criterion therefore gives joint tightness
of (V,U) in the Skorokhod J1 topology, and of X in the uniform topology.
This is applied to the JOINT vector, not to separate J1 coordinates
whose near-simultaneous jumps could otherwise be problematic.

The standard criterion used here is Aldous's stopping-time increment
criterion plus tight fixed-time marginals. The author-hosted primary
source *Weak convergence and the general theory of processes*, July
1981 draft, Section 4, condition (4.2) and Theorem (4.4), was checked:
<https://www.stat.berkeley.edu/~aldous/Papers/weak-gtp.pdf>.
Its proof under the marginal-tightness hypothesis covers Polish state
spaces; here the state is finite-dimensional.

The limit has no deterministic elapsed-time jump atoms. For precision,
on a deterministic interval [s,t], GPC3 gives expected drift variation
O(t-s), while Doob and GPC4 give a maximal martingale deviation bound
O(t-s). The flag count has the same bound. Applying these estimates
around a fixed time and then decreasing the interval proves that its
jump probability is zero in every subsequential limit. Thus fixed-time
evaluations used in the martingale passage are almost surely continuous
functionals at the limiting paths.

## 4. Retain the actual row as a compact random measure

Put `pi(dw)=(1 wedge |w|^2)nu(dw)`, a finite even measure, and define
on each actual path

    C_n(dr,dw)=q_n(r,w)dr pi(dw).                    (GPC8)

The deterministic class of measures satisfying

    lambda dr pi<=C_n<=Lambda dr pi

and invariant under w -> -w is compact for weak convergence of finite
measures on [0,H] times R^D. Domination by one finite measure gives
tightness; the two domination inequalities and reflection symmetry
are closed under weak convergence. In particular every such measure
has zero mass at a fixed time and on a fixed mark sphere.

Take the joint subsequence of source records, paths, and C_n. On the
limit canonical space retain C as an actual coordinate, revealing only
its restriction through the current time. It has a density

    C(dr,dw)=q(r,w)dr pi(dw),
    lambda<=q<=Lambda, q(r,w)=q(r,-w) a.e.           (GPC9)

The density has a predictable version for this augmented filtration.
Indeed for a countable determining family of bounded mark tests, its
cumulative integrals are continuous adapted absolutely continuous
processes. Their derivatives can be selected predictably by left-time
averages. Uniqueness of the resulting densities gives the same
measure-valued derivative; alternatively its predictable projection
agrees with it on that determining family. Reflection averaging fixes
an even version without altering C. This is a density of the retained
row-control measure, not a pointwise limit of Borel coefficients.

## 5. Full flagged martingale problems pass to the limit

A flag test is a pair of smooth bounded phase functions
`Phi(x,v,u)`, u in {-1,1}. Write

    D_w^g Phi(x,v,u)
      ={g(v+w)[Phi(x,v+w,u)-Phi(x,v,u)]
          +g(v-w)[Phi(x,v-w,u)-Phi(x,v,u)]}/[2g(v)].

The exact full flagged generator is

    A_q Phi=v.grad_x Phi+int D_w^g Phi q(r,w)nu(dw)
       +a_* int[Phi(x,v',-u)-Phi(x,v',u)]eta(dv').   (GPC10)

The last line changes only the flag at an EXISTING product receiving
mark. Since Q contains a_*eta, this is a genuine nonnegative flagged
jump generator. In a truncated-characteristic description its residual
drift is

    b_res=b_small-a_*int_(|v'-v|<=1)(v'-v)eta(dv').  (GPC11)

Thus GPC10 has not silently removed the compensation of reset marks.
For tests independent of u it is exactly the original full natural
generator.

For a fixed annulus delta<|w|<R, the integral in GPC10 is continuous
under the joint path/control convergence, outside a null set. One
precise proof uses a Skorokhod representation of the joint subsequence.
J1 path convergence gives convergence at almost every elapsed time and
a common finite pathwise bound on all velocities in that representation.
On a fixed mark annulus the integrand is uniformly continuous in the
bounded state variables. The error from replacing the prelimit path
by the limiting path therefore tends to zero in Lebesgue time and hence
against C_n, using its bounded time density. The remaining weak-control
integral converges because the limiting path has only countably many
time discontinuities and C gives them zero mass. The annulus boundaries
also have zero C mass. This argument never passes q_n through a
possibly discontinuous state evaluation.

The removed small-mark generator is uniformly negligible. Pairing the
increments and differentiating the Gaussian ground gives

    |D_w^g Phi|<=C_Phi |w|^2(1+|v|^2)exp(C|v|),
                                                   |w|<=1.

GPC2 and radial integration therefore bound its expected spacetime
absolute integral by `C delta^(2-sigma)`. The removed large-mark part
is bounded by the full receiving rate in GPC6. This proves convergence
of the COMPLETE generator integral in L1 after the annulus is exhausted.
The fixed annular integrals themselves are uniformly integrable by
the Lp generator bounds, or by their explicit reciprocal-ground bound.
The finite flag correction and transport pass directly by bounded
domination and the velocity moments.

The prelimit test martingale is a martingale relative to all retained
past records and row controls, because those controls were predictable
in its actual filtration. Test its increments against bounded continuous
functions of finitely many earlier path evaluations and cumulative
control integrals. Fixed-time evaluation continuity and the above L1
passage give the same identity in the limit. A countable determining
class and a monotone-class argument extend it to all bounded past tests.
The usual right-continuous completion then gives the full martingale
problem for GPC10 with the predictable q in GPC9.

Likewise, uniform X convergence and almost-everywhere V convergence,
with the common pathwise bound in the Skorokhod representation, pass
`X_r=X_0+int_0^r V_u du` exactly. Initial product factorization passes
by weak convergence of `Law(S_n,X_0^n,I_n) tensor eta`. The initial
receiving velocity is therefore still the independent eta draw at the
true original birth, not a velocity selected by a later event.

Local coordinate cutoffs and exponential tests identify the
semimartingale characteristics of GPC10. Uniqueness of the local
Levy--Khintchine triplet gives precisely GPC1, with the residual drift
GPC11 on the flagged representation, and zero continuous velocity
covariance. GPC5 also shows directly that no quadratic mass can
concentrate from vanishing marks into a hidden Brownian component.
The off-diagonal flag part of the kernel is exactly
`a_*eta(dv')` and no other term changes u. Hence the actual marked
receiving point process has compensator `a_* dr eta(dv')`.

The total flagged count is consequently Poisson with parameter a_*H
and has all fixed moments. This does not make the future phase path
independent of the incoming history. The actual receiver identity is
the compensator identity, valid with every nonnegative predictable
incoming test and every nonnegative Borel receiving test.

## 6. Physical time, color graphs, and the state-row distinction

Physical time has not been erased: it is S+r on every path. For any
bounded continuous occupation test psi, the retained occupation is

    E int_0^H psi(S+r,X_r,V_r,I)dr.                 (GPC12)

It converges under the joint construction. Restriction to a physical
interval inside every original lifespan is also legitimate: the two
physical endpoint levels remove only two elapsed times on each path.
This recovers the same aggregate colored physical occupation used in
CWG, with birth S mixed rather than disclosed to its decoder.

Suppose the SEPARATE fixed-noise compactness and PFF argument identifies
a Borel bit graph theta(t,Px) for these limiting occupation marginals.
Then the actual limiting paths satisfy

    I=theta(S+r,PX_r) for almost every retained physical time,
                                                   almost surely.  (GPC13)

This follows from the identified marginals and Fubini. It is not a
claim that a changing or discontinuous decoder passes under weak path
convergence. Since X is continuous, the same graph indicator is a
predictable incoming test at a flagged reset. Compensation gives

    E sum_(flagged r) 1_{I!=theta(S+r,PX_r)}
       =a_* E int 1_{I!=theta(S+r,PX_r)}dr=0.       (GPC14)

Thus the fixed graph holds at every flagged receiver as well. Its
reset-counted births have their literal eta product receiver and keep
the same original I and S records. Optional sampling and countable
test disintegration give actual post-reset martingale continuations,
as in NRS, without invoking a common Markov selection.

At the forward-equation level one may condition the retained q against
physical `(t,X_t,V_t)` to obtain a Borel state multiplier q_bar, still
even and between lambda and Lambda. Without GPC13, the two color rows
could differ after this conditioning. With GPC13, I is already
determined by `(t,PX_t)`, so the same conditional q_bar agrees with each
color's conditional row on its own occupation support. Both colored
forward equations then use that one state row. This is exactly the
segregated-support step of CWG, now attached to an actual marked law.

It does NOT say that the constructed paths solve the martingale problem
for q_bar. Their actual predictable compensator remains q(r,w), which
may retain more history. In particular a likelihood change on these
paths must use q, not an unjustified state-only substitution.

GLG applies directly to this actual conservative predictable-row law:
its exact reciprocal produces an equivalent ORIGINAL increment-even
path law and preserves every fixed zero event, including GPC13.
At the true product start the receiver changes from eta to r=g/int g
with the exact initial tilt. The flagged reset intensity is changed by
that reciprocal; it is not still called a constant-rate eta reset under
the original law. No uniqueness or spatial density conclusion follows.

## 7. Scope and source versions

This closes the actual-limit interface for a tight sequence of the
new Gaussian native cohorts. It does not construct a law for arbitrary
given Gaussian forward marginals; audit_pressure is separately examining
that different superposition problem. It also does not exclude the
resulting spatial graph or solve the original Holder target.

Dependencies read and used:

- GSN27 v1 `52f55be84a1069fdd195627714488a30d665ca57`: actual Gaussian source,
  true product birth, canonical drift, full moments and native fidelity.
- GLG27 v1 `6b1c9bd46e05b4bc651b473158e90b86c73b57b8`: reciprocal for an
  arbitrary given conservative predictable natural law.
- GAC27 v1 `c5ed7b56f27c1e7e12edbe338dce85758e9c38df`: full drift/bracket
  geometry and complete receiving tails.
- GEL27 v2 `486f6907661add1641c6785cfb8a856c9f8c3af7`: stronger deterministic
  endpoint exponent below 2a; v1 and its faster-schedule corollary are
  independently audited at `23e08358576cd85d6b41f0e94d5b1f9d81bfb449`.
- NRS27 v1 `583ed9a90d7b500a2c45f8335e213ff59512fdad`: exact flagged drift,
  receiver compensation, and post-reset disintegration distinctions.
- CWG27 v2 `365eddd66c37b4ff1eb362b1ef2024ded4e13b89`: physical-time
  retained graph argument and common forward row on segregated supports.

The primary Aldous criterion was checked as specified in Section 3.
The Roeckner--Xie--Zhang source used by NRS was also checked at its
Theorem 1.5 and global growth condition (1.18); that theorem is NOT
applied to the unbounded Gaussian row here. The direct retained-control
martingale passage is the argument in Sections 4--5.

Fixed authorized window: 2026-11-17 08:04:46--18:04:46 UTC.
