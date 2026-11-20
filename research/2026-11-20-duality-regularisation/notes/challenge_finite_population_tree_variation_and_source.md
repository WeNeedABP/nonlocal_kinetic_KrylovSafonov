# Finite population tree variations with the exact entropy remainder

Date: 20 November 2026. Author: `/root/native_challenge`.
Identifier: **FPV34**.
Status: exact actual-law mixture and directional derivative; exact
weighted full-height telescope; conditional finite-tree contact
criterion. No global optimality of the old frozen selector is
assumed or proved.

Complete inputs read: DCC34 **813ea29d621ab081a8ae44ffb27cabaed1ffaf48**,
independently audited at **0f04011e0d16e2b81cfe08b01e4637bfd9488631**;
DMC34 **cfc4389ba53194cf308f75f9b524cd23f92099f4**;
OHC34 **e38bb658a7c8500fd45cbc5ada16245785c23a00**; SPT34
**7c8ee5e27f5de05fdfca4a1d5bf7dc3017af0320** and its audit
**d822405cb61c9b59780675ed6388f56d15d5ee21**.
The scalar quadratic Bregman identity is inherited elementary
algebra, not a new entropy formula. Its role here is to justify a
finite privately randomized population operation without freezing
its actual nonlinear posterior by assertion.

## V1. A private mixture is an actual admissible finite control

Fix one finite native stage, a source box and one positive observation
age. Consider two pairs of actual stopped histories with the same
initial pair: a reference pair and an alternative pair. Each has
separate cohort rows bounded between ell and a finite upper bound,
and differs from ell on a finite symmetric annulus. Enlarge the
annulus and upper bound to encompass both experiments.

For each incoming cohort, privately choose the alternative history
with probability epsilon and the reference history otherwise.
Its exact live marginals and true exit measures are

    mu_i^epsilon=(1-epsilon)mu_i+epsilon mutilde_i,
    Xi_i^epsilon=(1-epsilon)Xi_i+epsilon Xitilde_i.   (V1)

DCC's per-cohort Markovization returns this history-dependent law
to the declared separate phase-row class. It preserves all these
marginals and every linear generator/source occupation. Therefore
the complete full-height source, including any fixed time weight,
is affine in epsilon:

    C_F^epsilon=(1-epsilon)C_F+epsilon Ctilde_F.    (V2)

This is an actual-law identity, not a comparison of frozen rows
at unrelated occupations. If both source costs are at most d,
the mixture is source-feasible. If only the reference is feasible,
V2 records the exact possible violation; feasibility is not automatic.

## V2. Exact nonlinear endpoint change

Apply any common positive observation kernel to the two live
endpoint pairs, obtaining a_i and atilde_i. Put

    a=a_0+a_1,  atilde=atilde_0+atilde_1,
    pi=a_1/a,  pitilde=atilde_1/atilde,
    aepsilon=(1-epsilon)a+epsilon atilde,
    E(a_0,a_1)=int a pi(1-pi),
    T_0=pi^2,  T_1=(1-pi)^2.

Ratios on zero alternative mass are arbitrary. Assume a>0 almost
everywhere where atilde>0; a strictly positive convolution kernel
and nonzero reference total mass suffice. Direct expansion gives

    E(a^epsilon)-E(a)
      =epsilon sum_i int T_i(a)(atilde_i-a_i)-R_epsilon,
    R_epsilon=epsilon^2 int [atilde^2/aepsilon]
                                           (pitilde-pi)^2>=0. (V3)

For completeness, the general quadratic concavity remainder is
`E(b)-E(a)-sum_i T_i(a)(b_i-a_i)=-int b(pi_b-pi_a)^2`.
Here `pi_epsilon-pi=epsilon atilde(pitilde-pi)/aepsilon`,
which proves V3 with the exact denominator.

The directional derivative needs NO square-density bound. Since
aepsilon>=epsilon atilde,

    0<=R_epsilon/epsilon<=atilde(pitilde-pi)^2<=atilde

pointwise in the integrand, and this integrand tends to zero when
a>0. Dominated convergence gives

    R_epsilon=o(epsilon).                         (V4)

Thus the true first variation is the frozen-reference posterior
pairing. The changing posterior is paid by the explicit nonnegative
remainder, not identified with the old one. Formula V4 also applies
after integration against any finite deterministic time/age measure,
provided the corresponding alternative total masses are integrable.

For a quantitative version, if atilde<=L a pointwise, then

    R_epsilon<=epsilon^2 L^2/(1-epsilon) int a.     (V5)

At a fixed positive age, compact source support and a positive
lower reference total mass, a polynomial positive kernel with
bounded compact-shift ratios supplies such an L. Its dependence
on the source compact and observation age must be retained. V4
is preferable when only an exact directional derivative is needed.

## V3. Exact full-height cost of a short tree

Let F_i>=0 be the chosen complete native height plus coercive P.
For an actual history starting at t_0, let tau be the true source-box
exit and set

    Y_t=F_i(t wedge tau,Z_(t wedge tau)),
    B_i=(partial_t+v.grad_x+L_k)F_i.

Here the stopped value is frozen after its true receiving exit.
For t_1>t_0 and chi(t)=T_*-t, stopped Dynkin and integration by
parts give EXACTLY

    E int_(t_0)^(t_1) chi 1_live (L_q-L_k)F_i dt
       =chi(t_1)E Y_(t_1)-chi(t_0)E Y_(t_0)
          +int_(t_0)^(t_1) E Y_t dt
          -E int_(t_0)^(t_1) chi 1_live B_i dt.    (V6)

The stopping jump and all its receivers belong to V6. If a private
finite DMC tree stays in a fixed finite collection of channels,
its ordinary-time duration tends to zero, its spatial excursion
tends to zero, and the declared subcritical moment controls the
bad-baseline/timeout tails, then at a fixed classical field stage
V6 converges to

    chi(t_0)[E F_i(t_0,x,V_terminal)-F_i(t_0,x,v)]. (V7)

This is precisely DMC's finite-node ordering, with all time and
spatial errors taken before a native limit. A fixed finite tree
whose nodes lie inside the box has no hard-height-stop obstruction
in OHC/DCC. Its exceptional actual box exits are still retained
until the stated tail estimate sends their cost to zero.

V7 concerns ONLY the short operation. If the alternative law then
continues from its new state, the source of that later continuation
also changes and remains in V2. It cannot be discarded when testing
a global kinetic objective or a full-horizon source constraint.

## V4. What genuine tree optimality would imply

Here is a precise static criterion, useful for a future global
kinetic costate argument. At fixed t,x let Phi_i(v) be a bounded
continuous terminal first-variation test, F_i(v)>=0 continuous
with sublinear growth, and gamma>=0 fixed. Put

    Psi_i(v)=gamma F_i(v)-Phi_i(v).

Suppose an ACTUAL variational problem permits all privately mixed
finite symmetric martingale trees from its source population and
is locally maximal for the terminal concave objective minus gamma
times the terminal linear height. V1--4 show that its first-order
tree inequality is

    E Psi_i(V_terminal)>=Psi_i(v)                  (V8)

at almost every source where arbitrary measurable localization of
the private operation is permitted. The pointwise statement is
obtained by testing every source subset; countably many dense
finite-tree parameters and continuity give the stated full family.

Apply DMC's dyadic tree aimed at v+a. Its far terminal mass is 2^-N
at v-(2^N-1)a. Bounded Phi_i and sublinear F_i make the far weighted
term tend to zero. Therefore V8 for every finite N implies

    Psi_i(v)<=Psi_i(v+a) for every a.              (V9)

This is global minimum contact in velocity at that actual source,
stronger than the one-centre midpoint condition. The sublinear
coercive term is compatible with the limit: 2^-N P(v_N)->0.

The premise is deliberately stronger than DCC's frozen-generator
optimality. A frozen selector only tests one instantaneous symmetric
split, which DMC's counterexample shows need not imply V8 for a
whole tree. Nor does a finite-horizon kinetic optimum usually have
the old instantaneous Phi_i as its terminal test: changing the
subsequent flow creates a backward costate. That costate and the
complete future source must be derived before applying V8--9.

## V5. Timing and observer restrictions

At one fixed bounded reference law and positive observation age,
ordinary weak continuity plus convolution lets a sufficiently short
operation freeze its endpoint test on a source compact. This does
not give a bound uniform over a reference row growing at the SAME
rate as the tree. SPT gives a genuine uniform time estimate for
its spatial-only tests, but those tests are not the phase tests
in the old current balance.

One potentially useful order is to fix a genuine near-optimal law
in a global control class, then admit a faster finite tree as a
variation in a larger finite upper bound. Such a comparison needs
global variational optimality in that union of control classes;
GST/DCC's fixed-point selector does not supply it. FPV provides
the actual mixture, exact nonlinear remainder and source cost for
that proposed argument, leaving its optimality and kinetic costate
obligations explicit.
