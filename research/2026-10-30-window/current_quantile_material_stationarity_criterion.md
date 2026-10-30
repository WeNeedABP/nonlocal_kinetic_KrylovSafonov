# Quantile stationarity needs a path chain rule, not a hidden uniform kernel bound

Date: 2026-10-30. Author: /root/sharp_current.
Status: exact conditional criterion and smooth-transform calculation,
author reconstructed; independent audit requested. The conditional rank
regularity premise is NOT established for the ancient sharp family.

Inputs: PTC, frozen b2e48bd3e2adf15c23fc469d1f9b6860b004ccca; SAE final
21b006a66e56446b271a1c868f7e213fa2f086e4; and SST
e7baf3a2c1aef98b9fd8e0e8624d68b7a621b5d4. Their actual-law hypotheses
and the separate audits in this window are retained. The short-window
OU projection argument is QSP3, 016d604d7cc1aef8288c425f35e3f171df9f37d9.

## QMS1. The actual rank process is continuous and marginally stationary

Consider the one-dimensional original or kinetic OU actual law on an open
positive-age interval J, with beta,kappa>=0 and all original stable
characteristics. Let

    F_t(x)=P(X_t<=x),             Y_t=F_t(X_t).

At every deterministic positive age PTC (or its short-window OU impulse
version) makes X_t nonatomic. SAE's actual-law open reachability makes
its spatial law have full support: start in a compact phase box of positive
probability a short time before the endpoint, then use its literal finite
receiver to enter any prescribed open spatial interval. Thus F_t is a
continuous strictly increasing bijection from R onto (0,1).

The CDF is jointly continuous in (t,x). Indeed continuous X paths give
weak continuity of its one-time law, and convergence of probabilities
to a nonatomic limit gives uniform convergence of their CDFs. A finite
grid/tail approximation proves the latter directly. Its inverse Q_t(y)
is therefore jointly continuous on J x (0,1): on compact time and rank
intervals, strict monotonicity and tightness trap the inverses in one
compact spatial interval and give the usual inverse-continuity argument.

Consequently Y has continuous paths and law(Y_t) is Uniform(0,1) at every
deterministic t in J. A readable bit is preserved exactly:

    I=chi(t,X_t)  implies  I=chi(t,Q_t(Y_t))

at the same occupation-almost-everywhere points. None of these facts says
that Y is absolutely continuous, a semimartingale, or an admissible
kinetic coordinate.

## QMS2. A sufficient conditional rank regularity premise

Suppose, IN ADDITION, that the actual Y paths are absolutely continuous
on compact subintervals of J, with derivative R_t, and that for every
compact J0 subset J and compact K subset (0,1),

    E int_(J0) |R_t|1_(Y_t in K)dt <infinity.          (QMS2.1)

Then there can be no nontrivial immutable bit readable from (t,X_t).

Proof. Local absolute flux for Y is now an explicit hypothesis. Its
untagged spatial marginal is fixed and uniform. SST3's bounded-
antiderivative argument, on the open rank interval (0,1), therefore
shows that the local current E[R_t delta_(Y_t)]dt is zero. Readability
makes the two tagged currents zero as well. Their continuity equations
and path continuity make each tagged Y marginal stationary.

It remains to obtain reverse absolute continuity for those conditional
rank marginals; no transformed stable-kernel theorem is needed. Let E
be a positive-Lebesgue-measure subset of a compact rank interval and
suppose one tagged marginal gives it zero mass. The bounded primitive
Phi_E(y)=int_0^y 1_E(a)da is then constant along almost every conditional
Y path, by its absolute continuity and the one-dimensional area-formula
chain rule. Choose an interior base time s, a positive-probability compact
phase event, and a target rank interval on which Phi_E differs from its
nearby initial value. Such a target exists because Phi_E is nonconstant.

For every sufficiently small h>0 the deterministic preimage of this
target under F_(s+h) contains one fixed nonempty spatial interval, by
the joint inverse continuity in QMS1. Original SAE reachability from
the compact phase event gives positive conditional probability that
X_(s+h) lies in that interval. Equivalently Y_(s+h) lies in the chosen
rank target, contradicting primitive constancy. Thus BOTH stationary
tagged rank marginals dominate Lebesgue null sets in reverse. They
cannot be separated by a binary rank decoder. This proves the claim.

This argument needs only original actual-law reachability, the two
rank regularity statements, and stationary rank marginals. It avoids
an unnecessary demand to prove that the transformed velocity has the
original uniform stable bounds. It still has a real, unpaid chain-rule
and local-variation premise.

## QMS3. The exact smooth spatial-coordinate generator

For comparison let Psi(t,x) be a supplied C2 function with p=Psi_x>0,
and define

    Y=Psi(t,X),
    R=Psi_t+p(V-kappa X).

Then dY=Rdt. Put Z=V-kappa X. Ordinary chain/Ito calculus gives

    dR=B(t,X,V)dt+p(t,X)dM,
    B=Psi_tt+2Z Psi_tx+Z^2 Psi_xx
                       -p[(beta+kappa)Z+beta kappa X]. (QMS3.1)

There is no quadratic-variation correction because X has finite
variation and R is affine in V. A jump w changes R by z=pw. Thus
the transformed even row is exactly

    k_t^Psi(z)=p(t,X)^sigma k_t(z/p(t,X)),
    lambda p^sigma<=k_t^Psi<=Lambda p^sigma.          (QMS3.2)

The symmetric compensation change is an odd integral on a bounded
annulus and vanishes. These are local state-dependent bounds, not the
original global constants. The new drift B is generally quadratic in
V; it is not silently called a linear kinetic OU drift.

On compact time/rank regions, a supplied smooth diffeomorphism with
continuous inverse has bounded original x preimages. Its local p and
derivative bounds, and original local flux, then pay QMS2.1 directly.
Bounded original steering paths also have bounded Y speed. Therefore
the qualitative primitive reachability used in QMS2 survives even if
p degenerates at spatial infinity. The global uniform version of UTM
is not being applied to the transformed coefficient in QMS3.2.

## QMS4. A normalization clock fixes the row but changes the question

At the smooth level one can set

    c(t,x)=p(t,x)^(sigma/(1+sigma)),
    u(t)=int_0^t c(s,X_s)ds,
    R^u=[Psi_t+p(V-kappa X)]/c.

At clock u, the velocity jump amplitude is (p/c)w and the jump rate
is divided by c. Its multiplier is

    p^sigma c^(-(1+sigma)) k_t(c z/p)=k_t(c z/p),

which has the original constant bounds and is even. Its drift is
the original generator applied to the displayed R^u, divided by c;
it need not be bounded or linear without further hypotheses.

More importantly this is a RANDOM state-dependent clock. Uniform rank
marginals at deterministic ORIGINAL times need not remain stationary
at deterministic u times. The original time in the decoder also becomes
a latent path variable. Thus this algebra does not preserve either of
the two conclusions for which quantile normalization was introduced.
Only a deterministic time change would preserve marginal stationarity
automatically, and p is generally not a function of time alone.

## QMS5. The remaining actual quantile debt

For the actual F_t, PTC gives atomlessness and a concentration modulus,
not a density. The formal expression

    R_t=partial_t F_t(X_t)+rho_t(X_t)(V_t-kappa X_t)
       =rho_t(X_t)[V_t-kappa X_t-b_t(X_t)],

where b is the conditional mean spatial velocity and the second equality
uses partial_t F=-rho b,

is not available without the CDF chain rule and the appropriate density/
flux traces. Even when the individual F_t are continuous, composing a
rough monotone spatial function with an absolutely continuous trajectory
need not give the required expected local variation. Time dependence
adds a separate unproved trace.

CMD's small signed measures (T G_n)mu_n concern the sharp fields G_n,
not the rank functions F_t. They do not establish QMS2.1. The inherited
PCC/CRR collision-density criteria are sufficient regimes for related
rank chain rules, but their premises have not been proved for this law.

The useful reduction is therefore precise: one may target absolute
continuity of the ACTUAL rank paths plus finite expected local rank
variation, instead of first proving a globally uniformly elliptic
transformed kinetic generator. No such rank estimate is claimed here.
