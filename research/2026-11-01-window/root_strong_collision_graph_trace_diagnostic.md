# Strong collision regularity does not transfer the ordinary graph

Date: 2026-11-02. Author: /root.
Status: explicit free-flow diagnostic; independent audit requested.
This strengthens MAP5's calculation at the new CIE/PRC interfaces.
It has ZERO jump source and is NOT a counterexample to the target.

## FGT1. The actual free law and its graph

Let mu_C be a nonatomic singular probability on a compact Lebesgue-null
Cantor set C in [0,1]. Let p be a bounded smooth strictly positive
probability density on R, with cumulative P. Write C_0 for the
cumulative of mu_C. Independently select one of two populations, each
with probability 1/2:

    population0: X_t=A, A has density p; V_t=0;
    population1: X_t=B+t, B has law mu_C; V_t=1.

The paths satisfy X'=V; velocities are bounded martingales. At each
time the position law is nonatomic and its cumulative is

    F_t(x)=(P(x)+C_0(x-t))/2.

It is continuous and strictly increasing. The ordinary phase occupation
is on the Borel graph v=1_C(x-t). The moving Cantor set receives no
mass from the density population. Let Q_t be the inverse cumulative,
R_t=F_t(X_t), and G_t=F_t(C+t). Every deterministic R_t is uniform.

The pushforward of mu_C shifted by t under F_t is exactly

    (F_t)_#mu_C,t = 2 1_(G_t)(m) dm.                (FGT1)

Indeed F_t pushes the entire position law to Lebesgue measure; on C+t
that law is precisely mu_C,t/2, and F_t is injective. Thus |G_t|=1/2.
The ordinary rank occupation has velocity1 on G_t and velocity0 on its
complement, up to null sets.

## FGT2. All positive tube powers and exceptionally strong time bounds

Take two independent copies and D=X-X', Y=V-V'. Same-population pairs
have Y=0 and never meet almost surely. Different-population pairs have
|Y|=1 and at most one meeting. Consequently their full crossing count N
satisfies N<=1 pathwise, and every exponential moment is bounded.

For every p_*>0, every probability mollifier eta_delta, and time interval I,

    E integral_I eta_delta(D)|Y|^(p_*)dt
      = (1/2) integral_I integral (p*eta_delta)(b+t)mu_C(db)dt
      <= (||p||_infinity/2)|I|,                   (FGT2)

when eta_delta is symmetric; with a nonsymmetric mollifier the two
orientations give the corresponding average and the same bound.
In particular the estimates hold uniformly for ALL positive tube
powers, including powers below1, and with a Lipschitz time modulus.
No joint-origin meeting or meeting accumulation occurs.

For each population the actual rank is monotone in time:

    population0: R_t=[P(A)+C_0(A-t)]/2 decreases;
    population1: R_t=[P(B+t)+C_0(B)]/2 increases.

Hence TV(R;[0,1])<=1/2 pathwise. Rank variation has exponential moments
of every order. Direct integration gives

    E TV(R;I)=(1/2) integral_I integral p(b+t)mu_C(db)dt
                                      <=(||p||_infinity/2)|I|. (FGT3)

The first population's variation can still be singular in time along
an individual path. Its average is Lipschitz in time.

## FGT3. Even a bounded base density does not give the graph trace

Define Xi=E[dR_t delta_(R_t,V_t)] as in PRC. For a bounded Borel test phi,
the two actual population variations yield

    Xi(phi)=(1/4) integral dt integral p(x)mu_C,t(dx)
        [phi(t,F_t(x),1)-phi(t,F_t(x),0)].

Using FGT1, this is the explicit finite signed measure

    Xi=(1/2)p(Q_t(m))1_(G_t)(m) dt dm (delta1-delta0). (FGT4)

Its base projection is zero; the projection of |Xi| has the bounded
density p(Q_t(m))1_(G_t)(m) with respect to dt dm. Its unique positive
velocity primitive with vanishing tails is

    M=(1/2)p(Q_t(m))1_(G_t)(m)
                         1_(0,1)(v) dt dm dv.       (FGT5)

Thus M has bounded BV velocity sections and Xi=-partial_v M. It is
exactly the actual meeting measure of PRC, not an arbitrary defect.
The ordinary graph over G_t has ONLY velocity1. Nevertheless Xi places
a nonzero negative mass at velocity0 over the SAME base G_t.
Even absolute continuity and a bounded density of the rank-current base
do not justify multiplying an ordinary graph identity into Xi.

## FGT4. Exact implication

Finite or exponentially integrable crossing counts, bounded rank
variation, a Lipschitz expected time modulus, every positive tube power,
a bounded base density, and positive BV velocity sections can all hold
while the ordinary graph trace fails. This example is not in any stable
lower-floor class. Any proof excluding a whole graph for the research
problem must use that actual lower jump source together with the actual
continuous-rank realization. Improving these geometric bounds alone
cannot supply the missing implication.

