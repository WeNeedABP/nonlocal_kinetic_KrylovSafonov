# HSP35 — Singular height superposition and individual optional traces

20 November 2026. Author: `/root/original_law`. Version 2.
The exact first version `0f346de7afaf21f7eb032a03b0568111041f216c`
remains unchanged in the sibling file. This version clarifies the
countable ambient core, finite-strip extension, and maximal-event limit.
**A compatible augmented particle-law theorem from the actual dynamic
contact experiments; independent audit requested.** The target remains open.

The new law below realizes the UNCONDITIONAL expected contact current.
It does not retain the original common-noise conditional filtration or
claim a realization for a prescribed discontinuous original coefficient.
Its physical velocity row remains predictable, increment-even, and in
the original ellipticity interval. A separate vertical singular activity
is retained. Its favorable height action is sufficient for individual
optional-height bounds even when that activity is not carried by the
instantaneous particle state.

Exact repository inputs:

* RTM35 v4 `5969621aa0537aa79c0c861e09593b4d25d8e413`;
* FMC35 v2 `1d723af2330db2f5f3102094df25ec09816c494b`, audited in
  `123ed993e8ce5d7ab4db599f2ffcf941abffba37`;
* HCL35 `7bbebc0f737be1d28f67366f9d00a3f5d381de22`, audited in
  `81dfc283ca5d591d400bd3b298a4522b266146db`;
* HAT35 `e09c0f8d5240cef68dfb1918f84a290a5059cf9f`, audited in
  `c2418ae7d0015195b5930bfebd2cbb338cbeccb1`;
* for the native trace only, EHT35
  `503304cdeba4d06b37e77bf1321ab7586672034a` and the actual HNU
  harmonic-union/plateau comparison, not an arbitrary auxiliary obstacle.

## S1. External superposition input and its exact role

We use Kurtz and Stockbridge, *Stationary Solutions and Forward Equations
for Controlled and Singular Martingale Problems*, Electronic Journal of
Probability 6 (2001), paper 17, DOI 10.1214/EJP.v6-90. Primary text:
https://www.maths.tcd.ie/EMIS/journals/EJP-ECP/article/download/90/90-179-1-PB.pdf.
Condition 1.2, Corollary 1.9, Theorem 1.11 and Corollary 1.12 were read,
as were the relevant clock statements in Section 2 and Remark 3.5.

The result used is their time-inhomogeneous singular forward-equation
representation, Corollary 1.12. It permits a finite activity measure
independent of the ordinary time-marginal measure. The controlled
operators must satisfy their continuity, domination, countability,
algebra and fixed-control pre-generator conditions. Its output matches
the ordinary marginals and the EXPECTATION of the singular activity.
It does not automatically identify the activity with a measure supported
on the particle path. Nor does the abstract result alone guarantee
cadlag paths in an unbounded original state space. The application checks
and the additional path argument below address these two distinctions.

## S2. Explicit finite-stage assumptions

Fix a finite physical strip and actual RTM/HCL experiments indexed by n.
Their globally defined actual receiving heights satisfy

    F_n>=0,   P_n F_n<=A,   A>=0,
    P_n=partial_t+v.grad_x+L_(k_n),
    lambda<=k_n<=Lambda,  k_n(w)=k_n(-w).              (S1)

The full stable operator is retained. All source locations are legal
before the actual source exit. The native domains, cutoff restoration
and moment parameters are chosen in the exhausting order in FMC; the
probability of a source exit on the fixed strip tends to zero. Every
finite-stage calculation includes the true exit state before freezing.

Let mu_n(t) be the genuine optimizing source probability. Its nonnegative
value controls its mean F_n and a positive relative physical moment.
The stopped value and maximal bounds are uniform as in FMC. In particular
the ordinary expected phase probabilities are uniformly tight on the
strip, and their entrance has a finite physical p moment for some

    0<p<min(1,sigma).

Include exact dynamic targets for the fixed physical graph-dense family,
for `phi_R(F_n)=R F_n/(R+F_n)` with rational R in [1,2] and every
integer R>=1, and for their mixed products with that physical family.
Include the transported cutoff products required in HAT, or their paid
graph-norm approximations. Every fixed coordinate mismatch tends to
zero in L1 of the time supremum. This follows from the actual value
penalty and its weak-L1 maximal bound in the stated diagonal.

These are actual target equations, not merely endpoint matching.
Their feature drifts use the ORIGINAL full source generators, and
their common-noise increments use the actual original receivers.
The added bounded features are covered by RTM's exact dynamic-feature
cancellation and finite-stage construction. The classical stage and
source box must still be chosen after their finite active radius.

HCL and HAT then give, writing

    r_n=F_n/(1+F_n),   S_n=A-P_n r_n>=0,

uniform total activity, physical activity tails, and source-height
activity tails. In particular the EXPECTED marked measures

    Pi_n=E[(1+S_n(t,a)) mu_n(t,da)dt
                  delta_(r_n(t,a)) delta_(normalized control)] (S2)

are tight on finite phase, finite height, time and normalized control.
The mean clock alone would not imply this; HAT's mixed-target tail
identities are essential.

## S3. A smooth complete joint core is actually identified

Use the ambient state space

    E=R^(2d) x R,   z=(a,r).

The finite-stage laws are supported on `0<=r<1`. The ambient real
height variable is used so every frozen Levy control below has a
pre-generator on ALL of E, including states at which that control
will not be admissible.

Let D be the algebra generated by 1, compact smooth physical tests
`psi(a)`, and `psi(a)f(r)` with f compact smooth on the AMBIENT real
height line. Equivalently the height factor lies in `span{1,C_c^infinity}`.
On each compact support class choose a countable graph-dense family and
take the algebra generated by their union. This separates ambient points
and has the countability required by the representation theorem. The
relevant graph norm controls value, `v.grad_x`, the first two velocity/
height derivatives, and their mixed second derivatives. No global uniform
separability of arbitrary bounded smooth height functions is asserted.

The mixed resolvent family identifies this core, not only continuous
height values. In the compact coordinate r,

    f_R(r)=phi_R(h(r))=Rr/[R-(R-1)r],
    h(r)=r/(1-r),  0<=r<1.                            (S3)

Parameter differentiation near R=1, equivalently the resolvent product
identity followed by coalescing parameters, puts every polynomial in r
in the C2([0,1]) closure of the span of 1 and rational f_R, R in [1,2].
The parameter derivatives converge in C2 because the denominators are
uniformly separated from zero on this parameter/state rectangle.
Polynomials are C2 dense in C2([0,1]): approximate the second derivative
uniformly and integrate twice. Thus all smooth height core tests are
identified. HCL's `C_f(1+S_n)` generator and jump-square bounds pay this
approximation uniformly in n after integration. Physical graph-norm
approximation is paid in exactly the same way.

For each fixed R>=1, choose a compact smooth extension of f_R from
a neighborhood of [0,1] to the ambient real height line.
The extension is required because E has a real height coordinate;
it does not change any admissible source or receiver evaluation.

## S4. Actual normalized controls and their closure

At each genuine source put

    q_n=1/(1+S_n),
    b_n=q_n P_n r_n=(A+1)q_n-1,
    zeta=r_n(receiver)-r_n(source).

The normalized joint jump measure is

    J_n(dw,dzeta)=q_n k_n(w)nu(dw) delta_(zeta_n(w)),
    -r_n<=zeta<=1-r_n.                                (S4)

Use HAT's smooth bounded nonradial truncation
`H(w,zeta)=(chi_0(w)w,zeta)` on `|zeta|<=1`.
The physical sharp-to-smooth change has zero drift by evenness.
The exact normalized generator is therefore

    C_n Phi=q_n v.grad_x Phi+b_n partial_r Phi
       +int[Phi(a+(0,w),r+zeta)-Phi(a,r)
                -chi_0(w)w.grad_v Phi-zeta partial_r Phi]J_n. (S5)

HAT proves compact closure of these characteristics. In that closure
one retains a possible vertical diffusion a>=0 and vertical jumps
`w=0,zeta!=0`. No physical diffusion or mixed physical-height diffusion
survives the small-joint-mark limit. A limiting control u has

    C_u Phi=q v.grad_x Phi+[(A+1)q-1]partial_r Phi
       +(a/2)partial_rr Phi
       +int[Phi(a_phase+(0,w),r+zeta)-Phi(a_phase,r)
                -chi_0(w)w.grad_v Phi-zeta partial_r Phi]J,

    a+int zeta^2 J<=1-q.                              (S6)

On physical marks w!=0, J has marginal `q k(w)nu(dw)` for an even
row in [lambda,Lambda]. Its physical far-tail mass is uniformly
bounded by `C L^(-sigma)`. The source/receiving restriction
`r,r+zeta in [0,1]` is closed. At q=0 the operator is purely vertical.

One precise metrizable control topology is obtained by recording the
bounded drift, q, and the joint Levy measure multiplied by
`|j|^2/(1+|j|^2)`, j=(w,zeta), on the polar blow-up of j=0.
The mass at zero records the diffusion limit. Its physical and mixed
blocks vanish by HAT A22. The uniform physical far-tail bound prevents
loss at infinity. The smooth truncation makes evaluations on D
continuous; Taylor expansion gives the directional limit at zero.
This gives a compact metrizable closure of the normalized controls.

The following inequalities are retained as CLOSED source/control
conditions for every fixed R, first on a countable rational family:

    C_u f_R(r)<=Aq.                                  (S7)

They are the literal concave-height inequalities from S1. At q=0,
`B f_R<=0`; the singular vertical operator is not asserted to have
only downward jumps. Convexity of f_R in the r coordinate and S7
also exclude a jump from finite r<1 directly to r'=1, as in HAT A27.

For each FIXED control u, S6 is the generator of a constant-characteristic
Levy process in (v,r), integrated kinetically in x. It is consequently
a positive-maximum-principle pre-generator on ambient E. Dividing it
by a positive constant q preserves that property. This verifies the
fixed-control requirement globally, not merely on admissible states.

## S5. The actual joint forward equation and its endpoint convention

Define the unconditional graph probabilities

    rho_n(t)=E[mu_n(t,da) delta_(r_n(t,a))(dr)].         (S8)

For every fixed core test, the expected target has uniformly bounded
variation by HCL; the common-noise martingale has zero expectation.
The uniform target mismatch transfers this compactness to the actual
graph moments. A countable Helly subsequence, core approximation and
probability tightness give a limiting probability family rho_t and a
marked activity Pi. At good convergence times the ordinary physical
marginal is the one already identified in FMC.

The derivative measure of each limiting core moment is the corresponding
`C_u Phi` pairing with Pi. Choose its RIGHT-CONTINUOUS representative.
At exceptional times this is obtained by approaching through good later
times. Tightness makes these consistent moment values an actual probability
rho_t. Thus rho_t is weakly right-continuous and has weak left limits.
The ordinary physical marginal is weakly continuous, since its generator
is bounded on compact smooth physical tests with respect to dt.

To avoid manufacturing an entrance value through a concentrated initial
layer, state the theorem on a closed subinterval [s,T] whose endpoints
have no atom for the finite time marginal of Pi, and whose entrance s
is a positive good time. Such endpoints form a full-measure set. Its
entrance law is the actual right-continuous rho_s. Its mean height is
at most the corresponding finite native entrance/elapsed-source budget.
An original time-zero concentrated layer is not silently identified
with a prescribed point entrance. Interior native applications permit
this positive-age entrance convention.

The exact marked marginal identity is

    (q Pi)(dt,dz)=dt rho_t(dz).                        (S9)

It follows before taking limits by cancellation of `q_n(1+S_n)=1`.
The marked control topology and HAT tightness preserve it. The disappearing
honest-exit probability removes only the missing live time; no source
equation is used after an illegal exit.

For every Phi in D and s<=t<=T the complete limiting balance is

    <rho_t,Phi>=<rho_s,Phi>
                   +int_((s,t] x E x U) C_u Phi(z)Pi(du,dz,dt). (S10)

At a time atom the right endpoint convention includes its full actual
activity. This equation follows by passing the exact expected target
identities, first distributionally in time and then using the selected
right-continuous representatives. It is not inferred from a finite
polynomial moment system.

## S6. Ordinary and singular disintegration, with no false density

On q>0, disintegrate the measure `q Pi` over `dt rho_t(dz)` and call
the control kernel eta_0(t,z,du). Define the ordinary generator

    A_u=C_u/q,  q>0.

Its domination weight is `1/q`, and its actual integral is finite:

    int (1/q) eta_0(t,z,du)rho_t(dz)dt=Pi{q>0}.       (S11)

Let `mu(dt,dz)` be the state/time marginal of `Pi|_{q=0}`, and let
eta_1 be its control disintegration. Define `B_u=C_u` on q=0.
This activity is finite but need not be absolutely continuous with
respect to `dt rho_t`, or even with respect to physical dt alone.

Equation S10 is exactly the singular forward equation

    <rho_t,Phi>=<rho_s,Phi>
      +int_s^t <rho_r,Ahat_r Phi>dr
      +int_(E x(s,t]) Bhat_r Phi(z)mu(dz,dr),          (S12)

where hats denote the indicated control averages. In particular,

    A_u psi=(v.grad_x+L_k)psi for physical psi,
    B_u psi=0,
    A_u f_R<=A,   B_u f_R<=0                          (S13)

on the corresponding actual source/control supports.

For the external representation theorem use the disjoint union of the
Polish control spaces q>0 and q=0. On the unused component define the
other operator to be zero. On the positive component `1/q` is continuous;
on the zero component take domination weight 1. Every core evaluation is
continuous in state and control, has the required per-test domination,
and has a countable graph-dense core. D is an algebra separating points,
contains 1, and both operators annihilate 1. S6 verifies every frozen
control's pre-generator property. Admissible source/receiver and S7
conditions are imposed on their closed state/control graphs; values of
the frozen ambient generator away from that graph remain legitimate.
S11 and finite mu verify the required local integrability.

For a literal application on the half-line, shift the good entrance s
to zero, adjoin an isolated inactive control with BOTH generators zero,
and extend rho constantly after T with no further singular activity.
Select that inactive control by the Borel ordinary-control kernel after T.
The controlled operators themselves stay time-independent and continuous;
there is no discontinuous time cutoff in the operator. No physical
ellipticity after the declared working strip is claimed or needed.

Kurtz--Stockbridge Corollary 1.12 therefore supplies a relaxed singular
martingale solution `(Z, Gamma)` with `Law(Z_t)=rho_t` and `E Gamma=mu`
(and the retained control disintegrations), so that

    Phi(Z_t)-Phi(Z_s)-int_s^t Ahat_r Phi(Z_r)dr
                  -int_(E x(s,t]) Bhat_r Phi(z)Gamma(dz,dr) (S14)

is a martingale for every core Phi. The singular measure Gamma is not
replaced by `delta_(Z_r) dxi_r`. Its separate state argument is retained.
Properties S13 hold Gamma-almost surely because its expected measure
has the corresponding support. They suffice for what follows.

## S7. Right-continuous paths and physical nonexplosion are proved separately

For a bounded core Phi, the martingale in S14 is of class D on every
finite strip: its stopped absolute values are dominated by a constant
plus the total absolute ordinary and singular variation, an integrable
random variable by S11 and `E Gamma=mu`.

The chosen right-continuous marginals and the core algebra give stochastic
right continuity. Indeed, for t<u,

    E|Phi(Z_u)-Phi(Z_t)|^2
       =E Phi(Z_u)^2-E Phi(Z_t)^2
        -2E[Phi(Z_t) int_(t,u] (Ahat Phi dr+Bhat Phi dGamma)]. (S15)

The first difference tends to zero by weak right continuity of rho.
The remaining absolute expectation tends to zero because it is bounded
by the expected total variation on shrinking `(t,u]`. Thus the class-D
martingale's right limit agrees with its original fixed-time value.
The usual right-continuous complete filtration and martingale
regularization now give simultaneous cadlag versions on a countable
core. Algebraic identities hold first at dense deterministic times and
then everywhere. The resulting separating-coordinate process is cadlag
in the compactified state determined by that core. This alone has not
yet excluded its boundary.

For physical nonexplosion let

    Q_t(x,v)=< (x-tv,v) >^p,
                 0<p<min(1,sigma).

On the fixed strip its material derivative is zero and its full stable
generator has a uniform upper bound C. This follows by a bounded Hessian
at small marks and the global p-Hölder increment bound at large marks.
Choose smooth nondecreasing concave caps `theta_M` which equal the
identity below M, become constant above 2M, and increase to the identity.
Then `Q_M=theta_M(Q_t)` is constant plus a compact physical core test,
has zero material derivative, and its original generator is at most C
by the concave jump formula. Its singular generator is zero.

Consequently `Q_M(Z_t)+C(T-t)` is a nonnegative supermartingale.
Its maximal inequality, followed by M increasing, gives

    P(sup_(s<=t<=T) Q_t(A_t)>=L)
                       <=[E Q_s(A_s)+C(T-s)]/L.       (S16)

Here A_t denotes the physical phase component, not the operator.
This excludes the physical boundary of the compactification at every
time. Smooth nonnegative height functions in `span{1,C_c^infinity}` that
vanish on [0,1] and are positive outside a slightly larger interval,
multiplied by local physical cutoffs, have zero values at dense times
because every rho_t is supported on [0,1]. Use a countable sequence of
such intervals decreasing to [0,1]. Their cadlag versions vanish at all
times and also exclude an abstract height-infinity boundary. Once
physical infinity is excluded, the height coordinate lies in [0,1]
at every time and is cadlag. This reconstructs
an E-valued cadlag state; it is not assumed from the abstract theorem.

The physical martingale problem in S13 has kinetic drift, even full
stable velocity rows, and no physical singular action. The usual
coordinate localizations identify its genuine physical semimartingale
characteristics. In particular X is continuous with `dX=V dt`, and
the velocity has the full row in [lambda,Lambda]. These coefficients
may depend on the augmented history.

## S8. Individual height supermartingales and true stopping times

The bounded height-only function f_R can now be removed from its
physical cutoff. Use the transported cutoffs of HAT. Their material
derivative is zero, their full physical generator and jump square are
`O(L^(-sigma))`, and the mixed jump commutator tends to zero after
integration by Cauchy--Schwarz and S11. For the singular operator,
the physical variable is frozen, so

    B_u(chi_L f_R)=chi_L B_u f_R.

Dominated convergence with the finite singular activity therefore
passes the full S14 identity to f_R. It follows from S13 that

    f_R(r_t)-A(t-s) is a supermartingale.              (S17)

This conclusion does not require Gamma to be carried by the actual
particle state: its contribution has the favorable sign at EVERY
state/control in its support.

Let `H_t=h(r_t)=r_t/(1-r_t)`, allowing H=infinity at r=1 for now.
Apply the maximal inequality to the nonnegative supermartingale
`f_R(r_t)+A(T-t)`. At a true crossing of `H>=L`,
`f_R(r)>=R L/(R+L)`. First use a threshold strictly below L and then
increase that threshold to L. This includes a supremum attained only
as a left limit, and does not assume that a cadlag function attains its
supremum. Finally increase R. The result is

    P(sup_(s<=t<=T) H_t>=L)
                        <=[E H_s+A(T-s)]/L.          (S18)

Thus the supremum of H on each finite strip is finite almost surely;
this excludes both a literal visit to r=1 and an unbounded approach to
it immediately before a downward jump. The height map is continuous
on the resulting random compact subinterval of [0,1), so H is cadlag. Monotone conditional convergence in S17 also
proves the individual supermartingale inequality

    E[H_tau | F_theta]<=H_theta+A E[tau-theta | F_theta]

for honest bounded stopping times `s<=theta<=tau<=T`, with the usual
integrability/localization convention. True jump overshoots are retained.
This is an individual-particle statement, not only a bound for the
conditional mean height of a reselected contact kernel.

The initial expectation used in S18 is finite. At good entrance times
it follows from the actual value/height bound, or by first passing each
fixed f_R source moment and then using monotone convergence in R.
Right-continuity extends it to the selected representative. No receiving
first-moment uniform integrability was inserted.

## S9. Native all-time epigraph trace

For this section add the genuine native joint lower-trace premise:
on the interior region in question there is a nonnegative jointly lower
semicontinuous extended height H_i^native such that any convergent
finite-height sequence of original source points whose native label
tends to i satisfies

    H_i^native(t,a)<=C liminf F_n(t_n,a_n).             (S19)

The actual HNU harmonic union and plateau relation, combined with EHT,
give this premise on their declared common native diagonal. It is not
a property of arbitrary smooth variational obstacles. Assume also the
actual native source-label purity from its paid source/jump certificate.

Marking the graph laws by the native label before passing to the limit
then gives, for ordinary time-almost every t,

    rho_t{H_i^native(t,a)<=C h(r)}=1.                 (S20)

The representation has these exact marginals. Fubini gives S20 along
almost every sample path at almost every time. On the same path the
physical phase and finite height are cadlag. Approaching any interior
time from good later times and using joint lower semicontinuity yields

    H_i^native(t,A_t)<=C H_t<infinity
                   at EVERY interior time, a.s.      (S21)

A right endpoint is handled inside a slightly larger legal strip; no
future trace outside the original region is assumed. Therefore S21
also holds at every honest stopping time in a compact interior strip.
Together with S18 it supplies an actual maximal finite-height carrier
and an all-time native trace for the constructed particle law.

## S10. What remains open

The construction preserves the unconditional expected compatible current
and supplies genuine individual height stopping estimates. It retains
all possible vertical diffusion, vertical jumps and singular activity;
their disappearance is neither needed nor asserted. It does not preserve
the common-noise conditional contact kernel or identify the singular
activity with a local path current.

Most importantly, S21 is an OWN-height trace. At a spatial crossing of
two differently colored physical paths their velocities may differ.
This theorem does not automatically give every receiving velocity at
that exceptional crossing time a finite height, or supply overlap of
the two spatial carriers. It therefore closes a particle-superposition
and optional-trace gate, not the unrestricted communication theorem.
