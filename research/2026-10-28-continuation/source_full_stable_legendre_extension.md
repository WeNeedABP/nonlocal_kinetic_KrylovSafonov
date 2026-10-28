# Full-stable mass-coordinate defects when sigma exceeds one

Date: 2026-10-28. Author: /root/source_geometry.
Status: auxiliary extension candidate; independent audit requested.
No whole Borel velocity graph or unrestricted spatial label is excluded.

## FSL1. Actual full-stable hypotheses

Let d=1 and 1<sigma<2. Work with an actual conservative kinetic law
X'=V, continuous X, cadlag V, zero symmetric-truncation velocity drift,
no continuous velocity martingale part, and predictable increment-even
kernel satisfying the full, untruncated bounds

    lambda |w|^(-1-sigma)<=K_t(w)<=Lambda |w|^(-1-sigma).

Choose 1<r<sigma and assume E(|X_0|^r+|V_0|^r)<infinity. Suppose the
WHOLE spatial spacetime occupation has a density rho. These assumptions
do not impose finite global second moments; those moments generally
fail for full stable tails.

The conclusions PLD1--5 and the QAE exclusion extend to this setting,
using the modifications proved below. In addition there is a localized
positive contact identity extending QDC without global second moments.
The finite total quantile-acceleration premise in QAE remains an EXTRA
premise. None of these statements derives spatial AC from the kernel.

## FSL2. Actual moment estimates and local spatial energy

Splitting velocity increments at a cutoff A and applying a large-jump
count bound and small-jump martingale maximal inequality gives

    P(sup_(0<=s<=T)|V_s-V_0|>A)<=min(1,C T A^(-sigma)).

The proof uses only the original predictable upper bound and increment
evenness. Integrating this tail proves finite expected r-th power of
the maximal increment. The velocity is a true Lr martingale: the small
jumps give an L2 martingale, and the compensated large jumps have
integrable total absolute size because sigma>1. Consequently

    sup_t E|V_t|^r+sup_t E|X_t|^r<infinity.          (FSL2.1)

For a smooth convex spatial test h with bounded h' and compactly
supported h''>=0, the original product formula is

    d[V_t h'(X_t)]=h'(X_t)dV_t+V_t^2 h''(X_t)dt.

The stochastic integral is genuinely integrable, without a global
second moment of V. Its small-jump part has bounded expected quadratic
variation, and its large-jump part has finite expected absolute
variation after compensation. The endpoint products are integrable
by (FSL2.1). Taking expectations therefore gives

    E integral_a^b V_t^2 h''(X_t)dt
       =E[V_b h'(X_b)-V_a h'(X_a)]
       <=||h'||_infinity(E|V_a|+E|V_b|).           (FSL2.2)

One can also obtain this equality by localization: the nonnegative
finite-variation term and the integrable martingale/endpoints pay the
limit. Choose h''>=1 on any prescribed compact spatial interval.
It follows that

    E integral_a^b V_t^2 1_(|X_t|<=R)dt<infinity. (FSL2.3)

Thus the phase law has finite LOCAL spatial second-velocity-moment
measure even though E V_t^2 can be infinite.

## FSL3. PLD survives with Lr quantiles

The potential U(t,x)=E[(x-X_t)_+] is finite. FSL2 permits the same
bounded-spatial-derivative calculation as PLD2 and proves, locally,

    D^2U=[[e,-m],[-m,rho]],

where m dt dx=E[V_t delta_(X_t)]dt and
e dt dx=E[V_t^2 delta_(X_t)]dt. The latter is locally finite by
(FSL2.3), and it is absolutely continuous with respect to rho dt dx.
The Hessian is positive semidefinite by conditional Cauchy--Schwarz.
Hence U is convex and locally W^{2,1}, with the same Alexandrov
expansion used in PLD.

The canonical quantiles satisfy the actual coupling bound

    integral_0^1 |Z(t,p)-Z(s,p)|^r dp
       <=E|X_t-X_s|^r
       <=|t-s|^(r-1) integral_s^t E|V_a|^r da.

Reflexivity of Lr and the difference-quotient criterion give
Z in W^{1,r}(dt dp), with u=Z_t. In particular almost every mass-rank
path is AC and differentiable at almost every time. The finite-current
argument of PLD3 gives u=(m/rho)(t,Z). Also

    ess sup_t ||u(t,.)||_Lr <=sup_t (E|V_t|^r)^(1/r).

The conjugate maximizer representative and the quantile push-forward
of physical exceptional sets are paid exactly as in PLD3--4. Only the
pointwise first-order quantile displacement is needed there, so r>1
is sufficient. Thus, for F=integral_0^p Z da and nu=-F_tt>=0,

    d nu_ac/(dt dp)=(e-m^2/rho)(t,Z(t,p)).          (FSL3.1)

Under a WHOLE velocity graph this vanishes. The relations Q=-F_t,
Q_p=-u, Q(0)=0, Q(1)=-E V_0 and the finite total nu mass on compact
time strips all remain valid. The endpoint modulus is now
|Q(t,p)|<=C p^(1-1/r), and the analogous bound holds at p=1 after
subtracting its constant trace. PLD5 is purely measure-theoretic and
applies unchanged.

## FSL4. QAE also extends to full stable tails

If |partial_t u|(Jx(0,1))<infinity on a nonempty interior time strip,
the QAE proof makes D_t E sqrt(1+V_t^2) singular under the whole-graph
premise. The original generator is nevertheless finite for this
entropy: small increments are bounded by C w^2, while large increments
are bounded by C|w|. Both are integrable against the full stable kernel
when 1<sigma<2. Its expected production is strictly positive by any
fixed nonzero annulus. Hence it has a nonzero AC time derivative,
contradicting the singular derivative exactly as in QAE.

This yields the full-stable version of that CONDITIONAL exclusion.
It does not establish the total variation premise.

## FSL5. Localized contact identity and why mass tails are controlled

For this section use the inherited actual tagged/untagged full-support
property TFS and the terminal position atomlessness consequence of MRE.
The latter is already proved in
`counterexample_probe_monotone_relations.md`, blob
a1bfbda233c048c15e137918726e92a04200d9c9 at main
334618b78943dc99502a3a640645c4ce9b95ac32, read in full for this argument.
It is not a new atomlessness claim. In d=1 every positive-time position
CDF is therefore continuous and strictly increasing. Weak time
continuity of the actual marginals implies joint continuity of
Z(t,p) on positive times and 0<p<1.

Take a smooth convex h with bounded h', bounded compactly supported
h''>=0, and let A_epsilon be QDC's Neumann mass heat operator. Put

    Phi_epsilon=A_epsilon[h'(A_epsilon Z)],
    C_epsilon(dt)=integral partial_p Phi_epsilon(t,p)nu(dt,dp).

The function Phi_epsilon is increasing in p because A_epsilon preserves
monotonicity and h' is increasing. Thus C_epsilon is nonnegative.
The paid mass-boundary identity in QDC3 and self-adjointness give

    (integral_0^1 h(A_epsilon Z)dp)''
      =integral_0^1 h''(A_epsilon Z)(A_epsilon u)^2 dp dt
        +C_epsilon.                                  (FSL5.1)

For fixed epsilon these products are legitimate. In fact u is uniformly
Lr in time, and A_epsilon maps Lr into C^k, so the smoothed quantile
is Lipschitz in time with values in C^k on compact time strips.

Here is the needed uniform tail argument. Fix a compact positive-time
strip J and R with supp h'' contained in [-R,R]. Full support and
continuity of the CDF at every time give a delta>0 such that

    Z(t,2delta)<-R-2,
    Z(t,1-2delta)>R+2                         for every t in J.

Joint interior continuity and the uniform Lr bound on Z imply uniform
convergence A_epsilon Z->Z on compact mass strips. This follows by
splitting the heat kernel into a nearby interior part and an exterior
Gaussian tail. Consequently, for small epsilon,

    h''(A_epsilon Z(t,p))=0 outside [delta,1-delta]
                                                   for every t in J.

The original first moment bounds imply that Z(t,p) stays in one compact
physical interval for p in [delta/2,1-delta/2]. By (FSL2.3) and
conditional Jensen,

    integral_J integral_(delta/2)^(1-delta/2) |u|^2 dp dt<infinity.

Thus smoothing the restriction of u to that mass strip converges to u
in L2 on Jx[delta,1-delta]. The omitted tail contributes at most

    C epsilon^(-1/2) exp(-c delta^2/epsilon)
                         sup_t ||u(t,.)||_L1

uniformly on the smaller strip, by the reflected-Gaussian Neumann heat
kernel bound. This tends to zero in L2. Therefore A_epsilon u->u in
L2 on the entire support of the kinetic term in (FSL5.1). Uniform
convergence of A_epsilon Z there and bounded h'' now give

    integral h''(A_epsilon Z)(A_epsilon u)^2 dp
       -> integral h''(Z)u^2 dp                  in L1(J).

This explicitly pays the tail-mixing issue; bare local physical energy
without this mass-strip and heat-tail argument would not suffice.

## FSL6. The localized positive contact measure vanishes

Assume the whole-graph premise. The original product formula in FSL2,
combined with d E h(X_t)/dt=E[V_t h'(X_t)], gives

    (E h(X_t))''=E[V_t^2 h''(X_t)]
                 =integral_0^1 h''(Z)u^2 dp.      (FSL6.1)

Since h is Lipschitz and A_epsilon Z->Z uniformly in Lr over compact
time strips, the left energies in (FSL5.1) converge uniformly to
E h(X_t). The paid kinetic-term convergence and (FSL6.1) therefore
show that

    C_epsilon ->0 locally weakly on J.             (FSL6.2)

For each chosen h and each sequence epsilon_n->0, positivity and
Fatou give

    liminf_n partial_p A_(epsilon_n)
       [h'(A_(epsilon_n) Z)](t,p)=0
                         for nu-almost every (t,p).        (FSL6.3)

This is a localized full-stable analogue of QDC's contact condition.
No finite global X or V second moment was inserted. Its interpretation
is still a necessary critical-quantile geometry, not an exclusion of
that geometry. The original arbitrary-kernel target remains unresolved.

## FSL7. Additional continuity consequence, with inherited inputs

Under TFS, MRE and the finite r moments, the functions
p(t,x)=P(X_t<=x) and q(t,x)=-E[V_t 1_(X_t<=x)] are jointly continuous
at positive times. For q use Lr continuity of V, continuity of X, and
P(X_t=x)=0. The integral identity

    Q(t,p)=q(t,Z(t,p))

holds at almost every time and supplies a continuous representative
at all times. Hence every one-dimensional measure partial_t Q(.,p)
is atomless, and nu has no atoms in its time projection. This also
follows in the finite-second-moment setting by differentiating the
pair-distance identity in PLD6. It is a consequence of the inherited
atomlessness theorem, not a new theorem about terminal spatial laws.
