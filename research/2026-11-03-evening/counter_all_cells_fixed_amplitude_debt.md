# Retaining every time cell improves the fixed-amplitude variation debt

Date: 2026-11-04. Author: /root/counterexample.
Status: complete auxiliary candidate; independent audit requested.
Abbreviation: MCD. This preserves frozen TVD and CTD and keeps the
occupation exponent as an explicit input.

## MCD1. Abstract original-occupation hypothesis and conclusion

Let J be a fixed compact time interval of positive length at most
one, B a bounded nondegenerate spatial interval, and I a binary tag.
Write

    mu_i(dt,dx)=dt P(I=i,X_t in dx).

Assume that for some fixed p>1 and c_0>0, EVERY time subinterval
H of J of length h and EVERY Borel E subset B satisfy

    mu_i(H x E) >= c_0 h^p Leb(E),       i=0,1.           (MCD1)

These are time-erased occupation lower bounds inside H. They do
not assert a time-retaining Lebesgue density. The proof may use
a different witnessing path event for each E; only the resulting
measure inequality (MCD1) is required.

Let m:J x B->[0,1] be jointly Borel, continuous in time, and put

    e=E integral_J 1_{X_t in B}|m(t,X_t)-I|dt,
    eta=1/16,
    A_eta=integral_B TV^eta(m(.,x);J)dx.

Here TV^eta is the truncated variation defined in CTD1. Then

    e >= c (1+A_eta)^(-(p-1)),                           (MCD2)

or equivalently, for e>0,

    A_eta >= c e^(-1/(p-1))-C.                          (MCD3)

Constants depend only on c_0,p,J,B and the fixed eta. This improves
CTD's one-cell exponent p to p-1 by counting ALL low-oscillation
cells. It is an original-occupation statement and performs no
law change.

A stronger formulation counts complete passages between the
two fixed levels 1/4 and 3/4. Let C(g;J) be the maximal number of
ordered disjoint pairs of times s_j<t_j<=s_(j+1)<t_(j+1) such that
one endpoint value is at most 1/4 and the other at least 3/4.
Both crossing directions are counted. Then

    integral_B C(m(.,x);J)dx >= c e^(-1/(p-1))-C.         (MCD4)

Thus the debt can be expressed as genuinely full crossings of a
fixed middle band, not merely as a sum of small oscillations.

## MCD2. All low-oscillation cells contribute

Let A=A_eta<infinity and choose

    G={x in B:TV^eta(m(.,x);J)<=2A/|B|},
    N=1+ceil(64A/|B|),       h=|J|/N.

Then Leb(G)>=|B|/2. CTD2's disjoint-pair counting lemma says that
the number of cells in an N-cell equal partition of J having
oscillation greater than 1/8 is at most

    16 TV^eta(m(.,x);J) <=32A/|B| <N/2

for x in G. Consequently AT LEAST N/2 time cells have oscillation
at most 1/8 at every such x.

For each time cell H_j, assign to each x in G with small
oscillation the first tag i in a fixed ordering satisfying

    |m(t,x)-i|>=1/4 for EVERY t in H_j.

Such a tag exists by the same range argument as VPD/CTD.
Call the resulting spatial sets E_(j,i). They are measurable
by the rational-time suprema and infima of the continuous
sections. For each fixed j, E_(j,0) and E_(j,1) are disjoint.
Across different j these sets may OVERLAP, deliberately:

    sum_(j,i) Leb(E_(j,i)) >= (N/2)Leb(G)
                                      >=N|B|/4.         (MCD5)

Apply (MCD1) separately to every E_(j,i). The time cells are
disjoint modulo endpoints of zero ordinary-time occupation, and
the two tags are disjoint. Thus every resulting term is a
disjoint part of the deficit integral even though a spatial
point can be selected in many different cells. Therefore

    e >= (c_0/4)h^p sum_(j,i)Leb(E_(j,i))
      >= (c_0|B|/16)|J|^p N^(1-p).

Since N<=2+64A/|B|, this proves (MCD2)--(MCD3).
The retained factor N is the complete improvement over CTD4.

## MCD3. Direct proof using complete middle-band crossings

This formulation does not require a variation assumption. Partition
J into any N equal cells H_j, of length h=|J|/N. Say x is good
for cell j if that cell contains BOTH a value at most 1/4 and a
value at least 3/4. Otherwise at least one tag i has deficit
at least 1/4 throughout that cell. Assign the first such missing
tag and denote the bad spatial sets by D_(j,i). For fixed j they
are disjoint; the union is exactly the bad set for that cell.

By (MCD1) and disjointness in time and tag,

    e >= (c_0/4)h^p sum_(j,i)Leb(D_(j,i)).

Hence the sum of the measures of all good cell sets is at least

    N|B| - (4e/c_0)h^(-p)
       =N|B| - C_(J,c_0) e N^p.                        (MCD6)

For each fixed x, every good cell supplies one ordered pair
making a complete crossing of the middle band. Pairs in
different cells concatenate in time order. Therefore the
left side of (MCD6) is bounded above by

    integral_B C(m(.,x);J)dx.

Choose an integer N comparable to e^(-1/(p-1)), with a sufficiently
small fixed multiplicative constant so that the second term of
(MCD6) is at most N|B|/2. For small e this proves (MCD4); enlarge
the subtractive constant to cover the remaining e.

All selected cell sets are measurable. The complete-crossing
number itself is Borel on C(J): the condition C(g;J)>=k is closed
under uniform convergence, by compactness of the finite ordered
time tuples. Within each selected pair the two levels remain
separated, so limiting endpoint times cannot coincide. Since
x->m(.,x) is a Borel C(J)-valued map, its crossing count is
measurable. This also supplies a direct interpretation of the
integral in (MCD4).

Every complete crossing has value change at least 1/2, so its
contribution to TV^eta is at least 1/2-eta=7/16. The pairs
concatenate as in CTD2. Thus (MCD4) independently implies a
fixed-threshold variation lower bound of the same order.

## MCD4. Already established input and the exact parameter slot

The inherited OSD constant, specialized and audited in TVD2,
proves (MCD1) with

    p=3+2sigma.

Consequently the unconditional-to-that-input improvement is

    A_eta >= c e^(-1/(2+2sigma))-C,                      (MCD7)

and the same lower bound holds for the integrated complete
middle-band crossing count.

In the OLU sharp family, the original deficit satisfies

    e_alpha<=C[alpha log(2/alpha)]^theta,
    theta=beta/(1+sigma+beta)>0,

for any fixed 0<beta<min(1,sigma). Thus (MCD7) gives

    A_eta >= c[alpha log(2/alpha)]^(-theta/(2+2sigma))-C,  (MCD8)

again with the same conclusion for the crossing count.

Any independently established improvement of the SHORT-INTERVAL
measure inequality to exponent p_new>1 replaces the exponent
2+2sigma in (MCD7)--(MCD8) by p_new-1. This is an exact parameter
substitution in the proof, not a new probability assumption.
For example an actual bound with p_new=2+sigma would give
the denominator 1+sigma. The present note does not assume that
improved input until its separate source is proved and audited.

## MCD5. Sources and remaining mathematical obligation

- CTD, counter_fixed_threshold_variation_debt.md,
  9c07d197c99b88d5134e30452b00a9d706be98d2: threshold definition,
  disjoint-pair counting lemma, and small uniform perturbations.
- TVD, counter_faithful_proxy_temporal_variation_debt.md,
  5cb41fbb76bc87e9cc82285514a26262c9f34a67: exact OSD scaling
  and compact tagged mass at every deterministic base time.
- TVD independent audit, comm_audit_temporal_variation_debt.md,
  0e6a8cb7215ab5531d661d68faeb5e5241979075.
- OSD, ../2026-10-28-window/label_rigidity_original_law_spatial_domination.md,
  40a62e217e9118f54d889d1f7dd9528051782d2c.
- VPD, counter_faithful_proxy_spatial_variation_debt.md,
  148e0ea29ca0fd471d4c6eb249db3a9e9c2660cd: the convenient
  explicit original fidelity rate used in MCD4.

Tiny-amplitude resonant oscillations can make ordinary BV diverge,
as the separate RVB classical calibration shows, while making no
complete crossing of this middle band. They therefore do not
pay the macroscopic complexity demanded here.

No upper bound for this crossing count or fixed-threshold variation
has been proved from the unrestricted kinetic equation. Such an
upper bound for the SAME faithful common-profile averages would
contradict sharp failure in d=1. All source-sensitive occupation
and full-profile obligations remain in force, and the unrestricted
exact target remains open.
