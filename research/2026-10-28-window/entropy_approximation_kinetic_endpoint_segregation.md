# Actual kinetic laws can have disjoint spatial endpoint laws

Date: 2026-10-28. Author: `/root/entropy_approximation`.
Status: new exact auxiliary construction; independent audit requested.
It is NOT a counterexample to the saved Holder target or to the LSP
spacetime-occupation obligation. It rules out a stronger, tempting
fixed-time martingale-overlap assertion.

## KES1. Precise statement and inherited input

Fix d=1, 0<sigma<2, 0<lambda<Lambda, and ANY prescribed T>0. There
exist one Borel kinetic jump coefficient k(t,x,v,w), even in w and
satisfying lambda<=k<=Lambda, one smooth compactly supported product
probability density h(x)g(v), and two conservative actual cadlag laws
P_0,P_1 with

    dX_t=V_t dt,
    K_t(dw)=k(t,X_t,V_(t-),w)|w|^(-1-sigma)dw dt,
    Law_(P_i)(X_0,V_0)=h(x)g(v)dx dv,

such that the spatial laws Law_(P_0)(X_T) and Law_(P_1)(X_T) are
mutually singular. Each is carried by a Lebesgue-null periodic Borel
set. The velocity has a finite cadlag value at T; the construction
uses no first moment of a full stable velocity and is valid also
when sigma<=1.

The input is the manuscript
`research/2026-10-28/manuscripts/all_order_kinetic_compactness.tex`,
section `A nonkinetic warning about arbitrary martingale laws`, especially
Theorem `Same-source nonkinetic segregation` and its complete finite-shell,
actual-law, and first-reset construction. It gives, for EVERY sigma and
strict contrast above, one periodic Borel coefficient khat(y,w),

    lambda<=khat<=Lambda,       khat(y,w)=khat(y,-w),

and two ACTUAL circle martingale laws Q_i with the SAME Haar initial
law. There are disjoint Haar-null Borel carriers A_i on the circle such
that

    E_(Q_i) int_0^L 1_(A_i^c)(Y_u mod P)du=0,      every L<infinity.
                                                               (KES1.1)

Here P=2pi and the generator uses real stable increments. The input is
not merely a pair of forward measures: the manuscript constructs finite
interlaced processes, passes their path laws to a limit, and samples at
the first explicitly marked Haar reset. The two solutions need not
belong to a common Markov selection. We retain that limitation.

The real-line lifting needed below is supplied in KES2. The endpoint
claim then follows from the exact terminal projection equivalence in
KES3--KES4 and the common-product initial lift in KES5.

## KES2. The nonkinetic antecedent has actual real-increment lifts

For clarity this interface is reconstructed from the inherited finite
construction, rather than inferred from an unspecified circle lift.
For each finite shell list, run the SAME interlaced process on R,
with its periodic base coefficient, starting from the invariant circle
probability represented on [0,P). Keep the real jump marks and the
flag attached to the fixed finite reset channel J(w). Its projection
modulo P and flag is precisely the inherited stationary tagged process.

The real laws are tight on each finite horizon. The stable upper bound
controls the number of jumps larger than R by C L R^(-sigma), and the
second moment of the compensated jumps of size at most R by
C L R^(2-sigma). These standard truncation estimates give compact
containment and the stopping-time increment bound; initial positions
are bounded. The flag has bounded fixed rate. In particular there are
no deterministic-time jumps in a limit.

For EVERY smooth compactly supported real test phi, the same shell-tail
calculation as in the manuscript gives

    ||(L_infinity-L_N)phi||_infinity
      <=C ||phi''||_infinity sum_(j>N) n_j^(sigma-2) ->0.          (KES2.1)

The finite generators applied to such a phi are continuous, and the
limit is continuous by this uniform convergence. Martingale identities
therefore pass on the real path space just as on the circle. Projection
modulo P still has the singular invariant law mu. Translation by theta
provides the second real law, and gluing the two kernels on the exact
periodic occupation carriers changes neither generator integral. The
result is two actual tagged real processes for one periodic khat, with
modulo-P occupations carried by the disjoint A_i.

Use the same reset J and let S be the first flag flip. Its compensator
is q dt and the destination modulo P is Haar. Thus E S=1/q and the
post-S initial point modulo P is Haar. Shift the process to S and then
subtract P floor(Y_S/P) from the ENTIRE shifted real path. This random
translation is known at the shifted initial time and the kernel is
periodic, so it preserves the real martingale problem. One can check
this on the countable events {floor(Y_S/P)=n}, using translated tests.
The smooth-test generators are bounded uniformly in n, so optional
sampling is integrable even when the real jump sizes have no first
moment. This produces real laws Q_i with

    Y_0 uniform on [0,P),
    real jump density khat(Y_(u-),w)|w|^(-1-sigma),
    E int_0^L 1_(A_i+P Z)^c(Y_u)du=0.                           (KES2.2)

The small-jump second-moment bound tends to zero with the truncation
radius, excluding any additional continuous martingale part in the
limit. Large jumps have finite count on compact time intervals. Thus
these are actual pure-jump stable-class laws, not just modulo-P tests.

Choose a deterministic a>0 at which BOTH laws in (KES2.2) are carried
by their disjoint periodic carriers. Almost every a has this property.
Only this common good deterministic time is needed below.

## KES3. Exact terminal projection and its deterministic stable clock

For any kinetic stable-class law on [0,T], put

    c(t)=T-t,
    tau(t)=int_0^t c(r)^sigma dr
          =[T^(sigma+1)-(T-t)^(sigma+1)]/(sigma+1),
    A=tau(T)=T^(sigma+1)/(sigma+1).

The terminal projection

    Z_t=X_t+c(t)V_t

satisfies dZ_t=c(t)dV_t, since the transport terms cancel exactly.
For t<T and u=tau(t), its operational-time jump density is

    Ktilde_u(dz)/dz
       =c(t)^(-1-sigma) K_t(z/c(t)).                           (KES3.1)

Consequently it lies between lambda|z|^(-1-sigma) and
Lambda|z|^(-1-sigma). Evenness cancels the change of truncation drift:
the difference between the cutoffs |w|<1 and |c(t)w|<1 is an odd
integrand on a finite annulus. This observation is valid for all sigma.
The operational-time process ends at Z_T=X_T. The coefficient can remain
predictable and path-dependent; no Markovization is necessary.

Conversely, let Y_u, 0<=u<=A, be an actual nonkinetic process with
predictable even stable density Ktilde_u. For t<T define

    V_t=v_0+int_0^t c(r)^(-1) dY_(tau(r)),
    X_t=Y_(tau(t))-c(t)V_t.                                   (KES3.2)

The first integral is interpreted with symmetric small-jump compensation
and the usual finite large-jump part; on each [0,T-epsilon] it is an
ordinary semimartingale integral. Its real jump density is

    K_t(w)=c(t)^(1+sigma) Ktilde_(tau(t))(c(t)w).                (KES3.3)

It has the SAME stable bounds lambda,Lambda, and zero truncation drift
by evenness. Integration by parts gives dX=Vdt on [0,T).

The apparently singular factor c(r)^(-1) creates NO missing endpoint.
Under (KES3.3), the number of V-jumps larger than 1 before T has expected
value at most C Lambda T. Thus this large-jump part has only finitely
many finite jumps almost surely. Its small-jump compensated part has
quadratic-variation expectation at most

    Lambda T int_(|w|<=1) w^2 |w|^(-1-sigma)dw <infinity.

It therefore converges almost surely and in L2 as t increases to T.
Together with the finite large-jump part and bounded initial velocity,
this supplies a finite cadlag V_T. No full first moment is asserted.
It follows that c(t)V_t ->0. The operational-time process Y has no
jump at the deterministic time A, because its jump compensator has an
absolutely continuous time marginal. Hence Y_(tau(t))->Y_A, not merely
Y_(A-), almost surely, and

    X_T=Y_A,       X_t=X_0+int_0^t V_r dr.                    (KES3.4)

The uniform stable test bound passes the martingale identities to T;
changing the coefficient on the single time {T} has no effect. The
process can be continued after T with an independent stable velocity
noise if a longer conservative law is desired.

## KES4. Apply the lift at any prescribed T without changing ellipticity

Start with the real Q_i of KES2 and their common good time a. Set

    b=(A/a)^(1/sigma),       Y^b_u=b Y_(u/b^sigma).

Its coefficient is

    khat_b(y,z)=khat(y/b,z/b),

with period P_b=bP, the same lambda,Lambda, and initial point uniform
on [0,P_b). At u=A the two laws are carried by the disjoint null sets
B_i=b(A_i+P Z).

Applying (KES3.2) gives the COMMON kinetic coefficient, for t<T,

    k(t,x,v,w)
       =khat_b(x+(T-t)v,(T-t)w).                              (KES4.1)

It is Borel, increment-even and between lambda and Lambda. The same
formula works for both choices i. Define any even admissible value at
t=T. The transformation is on actual paths and their characteristics,
so it produces actual solutions to this common kinetic martingale
problem, not just common weak forward equations. By (KES3.4),

    P_i(X_T in B_i)=1,      B_0 intersect B_1=empty,
    Lebesgue(B_i)=0.                                        (KES4.2)

## KES5. The initial phase law can be a common smooth product density

A harmless initial periodic translation makes the initial law in KES1
exactly a smooth compactly supported product, rather than a sheared
uniform strip. Choose a nonnegative h in C_c^infinity(R) such that

    sum_(n in Z) h(x+n P_b)=1/P_b.                            (KES5.1)

Such an h is obtained from a smooth bump eta whose periodic translates
cover R, by dividing eta by P_b sum_n eta(x+n P_b). Choose ANY smooth
compactly supported velocity probability density g.

Under each nonkinetic Q_i^b, denote its uniform initial representative
by r in [0,P_b). Adjoin an independent v_0 with density g, and then an
initial integer N with conditional probabilities

    P(N=n | r,v_0)=P_b h(r+nP_b-Tv_0).                        (KES5.2)

They sum to one by (KES5.1). Translate the WHOLE nonkinetic path by
N P_b. Because its generator and endpoint carriers are periodic, this
translation preserves the common coefficient and terminal segregation.
Now the kinetic initial position is

    X_0=r+N P_b-Tv_0,       V_0=v_0.

A direct change of variables from the uniform r and countable n shows
that its joint density is h(x)g(v), under BOTH laws. The translations
may depend on the initial data; they reveal no future noise and hence
preserve the martingale identities. Both h and g can be normalized as
probability densities; (KES5.1) already gives int h=1.

Since the common good a can be chosen arbitrarily large, P_b can be
arbitrarily small for fixed T. The initial spatial support can therefore
be placed in an arbitrarily small interval, while g can independently
have arbitrarily small bounded support. This last localization does not
assert confinement of the subsequent paths to that interval.

## KES6. Exact limitation: one endpoint is not spacetime occupation

The inherited tag is visible, for almost every t<T, through

    Y_(tau(t))=X_t+(T-t)V_t,

which is a phase projection involving VELOCITY. It becomes a pure
spatial projection only at t=T. Nothing proved here makes the tag
visible from (t,X_t) on a positive physical-time interval. There is no
claim of mutually singular spacetime occupations, no claim that these
laws arise from the MRP classical failure family, and no canonical
sharp-classifier or logarithmic-copy budget for them.

Thus this construction does not contradict the LSP obligation or the
original Holder target. It DOES show that common Borel stable generator,
common smooth product initial law, conservative literal kinetic
transport, and arbitrary stable order do not suffice to force a common
SPATIAL ENDPOINT component at a prescribed time. Any proof that replaces
the actual all-time label problem by that stronger generic endpoint
assertion would be false. Keeping the whole physical-time occupation
and the solution-selected information is essential.

## KES7. Independent external consistency check, not an input

The same terminal projection with sigma=2 transfers the classical
singular-marginal diffusion phenomenon to kinetic diffusions. The primary
paper C. Martini, *On the marginal laws of one-dimensional stochastic
integrals with uniformly elliptic integrand*, Ann. IHP Probab. Statist.
36 (2000), 35--43, printed pp.36--37, explicitly records a Fabes--Kenig
bounded uniformly elliptic continuous-coefficient diffusion whose marginal
at a fixed terminal time is singular. It proves non-atomicity, not
absolute continuity, for general uniformly elliptic stochastic integrals.
Source checked 2026-10-28:
https://www.numdam.org/item/AIHPB_2000__36_1_35_0.pdf

This source is only a consistency warning against silently importing an
endpoint density theorem. The nonlocal construction above uses the
repository's own full stable, actual-law antecedent instead.
