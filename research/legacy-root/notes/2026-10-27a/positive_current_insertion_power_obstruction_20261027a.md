# A positive passive current need not obey a power of insertion loss

Date: 2026-10-27. Author: /root/near_local_audit.
Status: complete auxiliary counterexample to a proposed estimate,
author checked; independent review requested.

This tests a specific possible improvement of HCB: combine AVI's finite
covariance-insertion budget with a square-root estimate for the positive
passive current. The simple pointwise estimate is false. The example
retains the NEGATIVE square in the exact passive-current identity.
It does not disprove an estimate that uses cancellations between current
sizes, copied horizons, or physical times.

Inputs read: AVI, amplitude_averaged_vertical_injection_20261026.md,
700c1ccc00840737c4e2656852ab6e8de2bd6772; APD,
arbitrary_prior_absolute_passive_divergence_20261026b.md,
3403c79f5fed7dbc3a8263963617fedb940908b1; and the passive expectation
identity in CFS/FNP. The positive construction below differs from APD:
the common atom has a hidden binary color and its two color branches
have different scalar jump amplitudes. Those hidden states are separated
at the end to give genuine distinct phase states.

## PIP1. Precise failed estimate

Fix any two slopes 0<c_-<c_+<infinity and any kappa>0.
There are a positive copied Gaussian covariance Sigma, one finite
current size q>0, and finite priors with deterministic binary colors
at DISTINCT states (x,0), using only the canonical maps c_- b and
c_+ b, for which

    T_pass>0,       L_ins ->0,
    T_pass/(L_ins^kappa) ->infinity.                        (PIP1.1)

Here T_pass is the ordinary first variation with its original posterior,
and L_ins is the nonnegative loss of posterior squared norm when an
independent vertical Gaussian of variance q is added to the observation:

    L_ins=R(P,F;Sigma)-R(P,F;Sigma+q E_v E_v^T).

Multiplying q by any fixed positive insertion-amplitude constant gives
the same conclusion. In particular neither

    (T_pass)_+<=C sqrt(L_ins)

nor the same right side multiplied by the square root of the bounded
PRE posterior error can hold uniformly in the prior. The constant may
depend on the FIXED slopes, q and covariance; the ratio still diverges.

The maps are independent of q and are the canonical tail transports
of scalar stable multiples. Their two-sided physical stable bounds
can be fixed at any prescribed strict contrast by choosing c_+/c_-.

## PIP2. A three-state latent calculation

First allow two hidden states at the same location. Put probability
(1-p)/2 at x=0 with color 0 and map c_- b, probability (1-p)/2 at
x=0 with color 1 and map c_+ b, and probability p at x=d with color 1
and either fixed one of the two maps. All velocities are zero.

Choose

    Sigma=[[2,-1],[-1,1]].

For these equal-velocity atoms the sufficient Gaussian statistic is
S=O_x+O_v. Conditional on hidden position x it has law N(x,1).
A vertical current displacement c_i B_q changes S by c_i B_q.
The original posterior color is

    m(s)=1/2+r(s)/2,
    r(s)=P(the rare atom at d | S=s).

Let L=log((1-p)/p), assume L>=2, and take d=sqrt(2L).
The exact posterior odds give

    r(s)=logistic(d(s-d)).                                 (PIP2.1)

For v>0 define

    A(v)=E_(N(0,v)) r(S),    B(v)=E_(N(0,v)) r(S)^2.

Both lie in [0,1], and B(v)<=A(v). The shifted variances at the
two common states are v_-=1+c_-^2 q and v_+=1+c_+^2 q.

Writing psi_i(m)=2 i m-m^2, direct expansion gives

    psi_1(1/2+r/2)=3/4+r/2-r^2/4,
    psi_0(1/2+r/2)=-1/4-r/2-r^2/4.

Consequently the COMPLETE contribution of the two common states is

    T_common=(1-p)/4 [A(v_+)-A(v_-)]
             -(1-p)/8 [B(v_+)+B(v_-)-2B(1)].

The original common-state A(1) terms cancel exactly. Using B<=A and
B(1)>=0 gives

    T_common >=(1-p)/8 [A(v_+)-3 A(v_-)].                   (PIP2.2)

The rare state's contribution is at least -p/4, because its color
is 1 and psi_1(m) lies in [3/4,1]. Thus

    T_pass >=(1-p)/8 [A(v_+)-3 A(v_-)]-p/4.                (PIP2.3)

In particular the negative square of the posterior displacement has
already been included. No unsigned cross-term estimate replaces it.

## PIP3. Exact tail exponents produce the positive lower bound

For every fixed v>1 there are 0<a_v<=b_v<infinity such that, for all
large L,

    a_v L^(-1/2) e^(-L/v)
       <=A(v)<=b_v L^(-1/2) e^(-L/v).                    (PIP3.1)

For the lower bound use r(s)>=1/2 on s>=d and the elementary Gaussian
tail lower bound at d/sqrt(v).

For the upper bound use r(s)<=min(1,exp(d(s-d))). Splitting at d gives

    A(v)<=P(N(0,v)>=d)
       +exp[L(v-2)] Phi(-d(v-1)/sqrt(v)).                 (PIP3.2)

The Gaussian tail upper bound controls the first term by
C_v L^(-1/2)e^(-L/v). In the second, its exponent simplifies exactly:

    L(v-2)-L(v-1)^2/v = -L/v.

Since v>1 is fixed, its tail prefactor is also C_v L^(-1/2).
This proves PIP3.1.

Because v_+>v_->1,

    A(v_-)/A(v_+) <=C exp[-L(1/v_- -1/v_+)] ->0.

Also p/A(v_+)->0, since 1/v_+<1. Therefore PIP2.3 yields

    T_pass >=c L^(-1/2) e^(-L/v_+)                        (PIP3.3)

for all sufficiently small p. Choose the FIXED q so large that
theta:=1/v_+<kappa. The same q is then used for the whole p sequence.

## PIP4. The information available to any Gaussian is only O(p)

Let Z denote the hidden phase state, while retaining the hidden
binary color F at x=0. Its conditional mean given phase is

    E[F|Z]=1/2 at x=0,      E[F|Z]=1 at x=d.

For any independent observation of Z, including either covariance in
PIP1, conditional Jensen gives

    Var(E[F|observation])
       <=Var(E[F|Z])=p(1-p)/4<=p/4.                       (PIP4.1)

Gaussian garbling makes L_ins nonnegative. Since the constant mean
square cancels, PIP4.1 shows

                            0<=L_ins<=p/4.

Together with PIP3.3, this proves

    T_pass/(L_ins^kappa)
       >=c L^(-1/2) exp[(kappa-theta)L] ->infinity,        (PIP4.2)

where the assertion is immediate if a denominator is zero.
The PRE error is bounded by one, so inserting its square root on
the proposed right side cannot repair that estimate.

## PIP5. Genuine distinct states and fixed stable ellipticity

For each fixed p replace the common color-0 state by (-epsilon,0)
and the common color-1 state by (epsilon,0), keeping their weights,
maps and binary colors; the rare state remains at (d,0).
Choose 0<epsilon<d/4.

As epsilon tends to zero, finite Gaussian mixture posteriors converge
at every finite observation. The bounded expectation formula for
T_pass and the bounded posterior-norm formula for L_ins therefore
give convergence to the latent quantities above. For each p choose
one strictly positive epsilon_p sufficiently small that

    T_pass,new >=(1/2)c L^(-1/2)e^(-theta L),
    0<=L_ins,new<=p/2.

This proves PIP1 for actual distinct states. There is no hidden-label
dependence at a coincident physical state in the final examples.

The maps T_i(b)=c_i b are odd, q independent, increasing and
bi-Lipschitz. Under stable Gaussian subordination, their pushforward
kernels are c_i^sigma times the same stable density. The map is
exactly the increasing tail transport of that density. Extending
the chosen coefficient by c_- off the three spatial states gives
a measurable admissible increment-even kernel. All stable bounds
are independent of p and epsilon_p.

## PIP6. Scope and a surviving possible alternative

The obstruction is local in the copied covariance/current channel.
It defeats a naive route that bounds each positive current by a
fixed positive power of AVI's insertion loss and then applies
Cauchy--Schwarz or another power inequality.

It does not prove that a carefully weighted ALL-q/ALL-h signed
estimate, or a full positive-current estimate that uses additional
scale information, is false. Nor does it produce a physical-time
trajectory with a small PDE source. CFS/BFP and HCB remain separate:
the former control full frozen signed budgets, while the latter
uses an explicit color modulus.
