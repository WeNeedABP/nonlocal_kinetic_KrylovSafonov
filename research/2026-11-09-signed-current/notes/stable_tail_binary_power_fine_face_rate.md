# Stable tails make the binary power fine exponent depend on the power

Date: 2026-11-09 UTC. Author: `/root/coefficient_potential`.
Abbreviation: PFR.
Status: **proved genuine-copy rate calibration; not a native counterexample**.

The small-power current estimate BPC has clock `C p/tau`. To use it,
one must compare this clock with the fine rate of the SAME power
entropy. A Brier-risk rate for a smooth or randomized threshold is not
automatically that rate. Full stable tails provide a simple exact test.

The first construction below uses the genuine kinetic stable copy on
Euclidean phase space and a fixed smooth threshold field. Its Brier
risk has order `tau`, while its degree-one power entropy has order
`tau^p` for every fixed `0<p<1`. The second construction records a
related lower bound for the product-birth measure form and the fixed
transported-Student observation used in DCA/NDC. Neither construction
asserts the native small-error physical-time premises.

## 1. A smooth Euclidean pure-tag prior

Fix `d>=1`, `0<sigma<2`, and `A_0>0`. Let `g_tau` be the genuine
reflected kinetic stable density with characteristic function

    ghat_tau(xi,eta)
      =exp[-A_0 c_(d,sigma) int_0^tau |eta-r xi|^sigma dr].
                                                               (PFR1)

Choose smooth compactly supported probability densities `f(x)`,
`r_0(v)`, and `r_1(v)`. The last two supports lie in small disjoint
balls about `-e_1` and `+e_1`, respectively. Both have positive
density on a smaller ball. Define the two colored finite measures

    mu_i(dx,dv)=(1/2) f(x) r_i(v) dx dv,
    P_(i,tau)=mu_i*g_tau,
    P_tau=P_(0,tau)+P_(1,tau),
    u_tau=P_(1,tau)/P_tau.                           (PFR2)

The initial immutable bit is phase-readable exactly. A bounded smooth
field `W(v)` can equal zero on the first velocity support and one on
the second. Thus the same bit is `1_(W>theta)` for EVERY revealed
`theta in [1/4,3/4]`. This is already a fixed smooth-threshold example;
independent threshold randomization does not change its observation.

The two finite-measure information quantities are

    r(tau)=int P_tau u_tau(1-u_tau),
    E_p(tau)=int P_tau [u_tau(1-u_tau)]^p.           (PFR3)

They both tend to zero at the identity fine face for fixed `p>0`.

## 2. The full stable tail gives an order-tau opposite-color density

Because each `mu_i` is smooth and compactly supported, its Fourier
transform is rapidly decreasing. Differentiating PFR1 at zero and
using Fourier domination by a fixed polynomial proves, uniformly in
phase,

    P_(i,tau)=mu_i+tau A_0 L_nu mu_i+o(tau).        (PFR4)

Here `L_nu` acts only in velocity. The reflected kinetic displacement
has zero first-order spatial contribution at zero. This argument uses
the actual full stable multiplier, not a truncated jump law.

Take a compact phase set `K` of positive Lebesgue measure on which
`f` and `r_0` are bounded below, strictly inside the first velocity
ball. On `K`, `mu_1=0` in a neighborhood, while

    L_nu mu_1(x,v)
      =(1/2) f(x) int r_1(v+w)|w|^(-d-sigma)dw
      >=c_K>0.                                     (PFR5)

The separation of the two velocity balls makes this an ordinary
absolutely convergent positive integral. These are genuine retained
marks in the full stable tail. PFR4 consequently gives, for all
sufficiently small `tau` and every output in `K`,

    c tau<=P_(1,tau)<=C tau,
    c<=P_(0,tau)<=C,
    c tau<=u_tau(1-u_tau)<=C tau.                   (PFR6)

The constants and the positive time threshold in this statement are
independent of `p`.

An upper Brier bound follows from the estimator which assigns the tag
according to the sign of the observed first velocity coordinate. The
incoming velocity support has a fixed distance from the separating
hyperplane. A mistake requires a fixed-size velocity increment of
the stable copy, whose probability is at most `C tau`. One can check
this bound directly by splitting off jumps above a fixed radius and
using the quadratic estimate for the symmetric compensated small
jumps. Both pieces have cost `O(tau)` at that radius. Together with
PFR6 this proves

    c tau<=r(tau)<=C tau.                          (PFR7)

Since `P_tau` has mass one, concavity of `x^p` gives
`E_p(tau)<=r(tau)^p`. The lower bound follows by integrating PFR6 on
`K`. Therefore

    c_K(c tau)^p<=E_p(tau)<=(C tau)^p,
    0<tau<tau_0,
    0<p<1.                                         (PFR8)

For each fixed `p`, the exact fine power is thus `tau^p`, up to finite
constants. The lower constant is displayed as `c_K c^p` so the
dependence on `p` is visible. In particular, for any fixed `gamma>0`
and any fixed `0<p<gamma`, there is NO finite constant (even one
depending on `p` and all the chosen smooth data) for an estimate
`E_p(tau)<=C_p tau^gamma` down to zero.

This statement does not exchange the limits `p downarrow0` and
`tau downarrow0`. At every positive `tau`, both colored stable-copy
densities are strictly positive everywhere, and the entropy tends
to the total mass as `p` tends to zero.

## 3. Product spatial birth labels with a transported Student

Here is a separate calibration with the product-birth measure FORM
used in FPC/DCA. It does not assume that a product convolution
propagates under an arbitrary physical row.

Choose two compactly supported smooth spatial probability densities
`f_0,f_1` in separated balls, and a common Student receiver
`r_b(v)` with two-sided bounds comparable to `\langle v\rangle^(-k_b)`,
where `k_b>d+sigma`. Let the observation Student have exponent
`k_H>d`, with two-sided bounds comparable to
`\langle w\rangle^(-k_H)`. The natural observation choice is
`k_H=d+sigma`. Fix both scales. Set

    B_i(dx,dv)=(1/2) f_i(x)r_b(v)dx dv,
    C_tau: k_tau=g_tau*(D_-tau)#r_H,
    D_-tau w=(-tau w,w).                            (PFR9)

At `tau=0` the observation is a pure vertical convolution, so the
spatial birth tag remains perfectly readable. Its power entropy is
zero. The joint density of an independent birth velocity and the
transported Student increment, before the genuine copy is added, is

    H_tau(x,v)=tau^(-d) r_H(-x/tau)r_b(v+x/tau).
                                                               (PFR10)

Let `a_b=k_b+k_H-d>0`. If `x` stays in a compact annulus separated
from zero and `v` in a fixed compact, the two full Student tails give

    H_tau(x,v)>=c tau^(a_b),
    0<tau<tau_0.                                    (PFR11)

Choose a compact output set `K_b` strictly inside the first spatial
ball and a bounded velocity set. Convolving the second spatial birth
density against PFR10 gives at least `c tau^(a_b)` on a neighborhood
of `K_b`. The genuine kinetic increment tends to zero in probability,
so adding it preserves this lower bound, after shrinking `K_b` if
needed. The total copied density is uniformly bounded above: before
that increment it is an average of `f_i(x+tau w)r_b(v-w)`, and
convolution preserves its supremum bound.

The first colored density tends uniformly on `K_b` to
`(1/2)f_0(x)(r_b*r_H)(v)>0`. For example, uniform continuity and
boundedness of `f_i,r_b`, followed by domination over the probability
law `r_H`, prove the Student part; the resulting family has bounded
phase derivatives, so the genuine approximate identity causes no
additional difficulty. Consequently the copied posterior on `K_b`
satisfies

    u_tau(1-u_tau)>=c tau^(a_b),
    E_p(B C_tau)>=c_K(c tau^(a_b))^p.               (PFR12)

For every prescribed positive rate exponent `gamma`, choosing a
fixed `p<gamma/a_b` again excludes a fine estimate
`E_p(B C_tau)<=C_p tau^gamma`. The retained transported-Student
tails alone suffice for this conclusion. No true source event is
removed and no cutoff or moment limit is exchanged with the fine
limit.

PFR12 concerns the frozen product-birth measure and the exact analytic
observation. It is not a propagated-product assertion, a realization
of all native source premises, or a statement about a positive-age
actual cohort. Its purpose is to show that the product form itself
does not create a fine exponent independent of `p`.

## 4. Consequence for a power-current closing argument

Suppose a candidate ledger has the singular clock `C_* p/tau`.
Gronwall at a positive fine floor multiplies that face by a power
`tau^(-C_* p)`. A rate in Brier risk cannot be inserted for the
power entropy without conversion. PFR8 gives a fully genuine-copy
case in which the comparison is between exponents `p` and `C_* p`,
not between `1` and `C_* p`. PFR12 gives the analogous finite
coefficient `a_b p` for the product-birth/Student calibration.

Reducing `p` alone therefore does not establish the needed strict
exponent inequality in these constructions. This does not prove that
the BPC clock is sharp for a native first-source cohort, or rule out a
better signed estimate retaining its negative collision square. Such
an estimate would have to use additional native information. The
physical entropy baseline in BPC and the removed-receiving debit in
KRD remain separate exact obligations.

## Exact supporting sources

- BPC, `degree_one_binary_power_current_and_physical_baseline.md`,
  blob `0ebe305b97559dbe0e760eb4f7559abbaa78b752`.
- NDC, `natural_student_all_order_deterministic_characteristic.md`,
  blob `8051538753ced208baf029f70db0987ca50bc181`.
- FAS, `fast_student_sources_unify_all_order_current_and_transport.md`,
  blob `655afc4010e7585428f10ff8f6827bedbb64d677`, for the identical
  two-Student density PFR10 and its genuine-source tail conventions.

The present rate calculation is direct and does not invoke a theorem
about the authoritative kinetic equation's regularity. That target
remains unresolved.
