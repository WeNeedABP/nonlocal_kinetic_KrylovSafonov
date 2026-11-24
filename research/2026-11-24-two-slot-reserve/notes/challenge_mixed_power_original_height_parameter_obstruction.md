# Original low-height sources constrain a mixed-power static reserve

Date: 24 November 2026 UTC. Author: /root/challenge.
Identifier: **MPP38**, version 1.
Status: written static obstruction, pending independent review.
It challenges a proposed remaining-current premise, not the proved
gray-copy allocation MGC38 and not the original kinetic target.

## 1. The exact missing mixed-current claim being tested

MGC38, transfer_mixed_power_gray_copy_allocation.md, exact blob
c81875ad9f5aa39f47132edf7008d057cbe0c8f0, uses powers p for the
two original colors and eta=pk for the added gray coordinate.
All coordinates share the same Moreau penalty k and Gaussian observer.

Its constant gray floor c a_g S_g is allocated to the gray copy.
Define the remaining physical current exactly by

    P_rem=P_mix-c a_g int S_g dmu dnu_sigma,

where the subtracted integral is the declared spatially constant
gray relaxed floor. The true gray receiving Bregman remainder
and quadratic receiving square stay inside P_rem. They are not
discarded in the counterexample.

A natural but unproved static strengthening would be

    P_rem+C_E k E_b
       >=a_* (pk)^beta kappa^(sigma-2)V_original
                                  -C_D p kappa^sigma M,          (1)

with fixed a_*>0 and finite C_E,C_D. V_original sums only the two
original-color Fishers. It does not demand an enhanced reserve for
gray Fisher, which MGC has already paid at its natural power.

The result below excludes (1) for part of the otherwise compatible
parameter range, using exact small original gray mass and a fixed
positive original-color gap. A stronger actual-history theorem
may use additional information not present in these static data.

## 2. Exponent range and counterexample statement

Fix 0<sigma<4/3 and beta=sigma/2. Choose

    max(0,2-2/sigma)<a<1/2,
    a<b<1-beta+a(2beta-1),                            (2)
    a(1-beta)<r<1-beta+a beta-b.

The interval for r is nonempty exactly by the upper bound on b.
The interval for b is nonempty because
1-beta+a(2beta-1)-a=(1-beta)(1-2a)>0.
The indicated interval for a is available when sigma<4/3.

Set

    k=p^(-a), H=p^(-b), G=1/H, delta^2=p^r,
    Gamma=pI, kappa^2=1/p, eta=pk.                    (3)

There are finite priors and smooth original disjoint compact
features v_0,v_1, with two original labeled cohorts of mass 1/2,
original gray mass of order G, original own means tending to one,
and fixed positive original-color envelope gap, for which (1)
fails as p tends to zero. The completed features are exactly

    b_0=v_0/sqrt(1+epsilon), b_1=v_1/sqrt(1+epsilon),
    b_g=sqrt(1-v_0^2-v_1^2+epsilon)/sqrt(1+epsilon),

with positive epsilon<=1/H. They are evaluated through their own
mixed-power source optimum and actual canonical receiving values.
Every bounded even physical row is covered by the upper estimates;
thus a static raw optimizer cannot evade this obstruction.

For example MGC's proposed values at sigma=1,
a=1/4 and b=(5-3beta)/8=7/16, satisfy (2).
One may take r=5/32. This does not contradict MGC's valid conditional
accounting; it excludes proving its missing premise (1) on the
unrestricted static class at those parameters.

## 3. The bad block uses an ORIGINAL small feature

Take the MRS37 two-sheet prior of mass G:

    mu_bad=G[(1/k)delta_0+(1-1/k)delta_A],

where A has nonzero physical and transverse components. On the
rare sheet let original v_0=delta chi with a true rare plateau
and far zero collar; on the common sheet let original v_0=0
for every physical receiver. Put original v_1=0 on both.
The cutoff chi is the one in NPS38 and NPC38.

This labeling is different from NPS38 Section 6: the small
coordinate here is an ORIGINAL color. The near-unit positive
coordinate is the added gray slot and uses exponent eta=pk.
The original quadratic and linear gray masses of this block
are both comparable to G.

The original power-p slot is exactly the homogeneous MRS37
feature, after the fixed normalization 1/sqrt(1+epsilon).
Consequently

    |P_original,bad|+k E_original,bad
                   <=C G delta^2[I_sigma(p)+R^(-sigma)],
    V_original,bad>=c G delta^2/p.                    (4)

The full singular small-mark layer in I_sigma is retained.
No receiving source is chosen independently of its old output test.

## 4. Positive-complement estimate with the larger power eta

Here is the needed mixed-power adaptation of NPC38, source blob
94e77d41bdaacee6776376c8de942e4a1ed769cf.

First ignore the common normalization, which rescales squared
quantities by 1/(1+epsilon). The gray native values lie between
d=sqrt(1-delta^2) and one. Its exponent is eta and its source
power is m_g=2/eta. The same minimum/maximum argument gives

    d/c<=s_g<=1/c

at every original source and every true gray receiver.
The exact raw test is now

    Psi_g=c[(1-eta)J_g+eta k s_g(b_g-s_g)
                                      +k(b_g-s_g)^2].

Writing e=1-d=O(delta^2), expansion around the constant native
value one gives the global completed-receiver bound

    |P_g(z,hL)|<=C[e+eta k e+k e^2]
                  <=C(delta^2+k delta^4),             (5)

because eta k=pk^2<=1 for a<1/2. The original material subtraction
is included: its source price is at most C(1+k e), and the
native increment is at most e.

For completeness, the small-mark part remains exponentially
flat at either sender. Use the exact own-source likelihood ratio

    R_g(y)/s_j^(m_g)=(1+alpha(y)beta)/(1+alpha(y)),
    beta=(s_l/s_j)^(m_g).

Its amplitude shift obeys

    |log beta|<=C delta^2/eta=C delta^2/(pk).

The Gaussian base likelihood alpha is still determined by
Gamma=pI, so its overlap expectation on a fixed physical source
neighborhood is bounded by a polynomial in 1/p times exp(-c/p).
The adverse amplitude factor is exp(C delta^2/(pk)), and
delta^2/k tends to zero. It is therefore absorbed into a fixed
fraction of the geometric exp(-c/p), exactly as in NPC38.
Outer Gaussian differentiation to order two adds only polynomial
factors in 1/p and 1/eta. Canonical source differentiation adds
only polynomial factors in m_g,k and their fixed powers.
All are absorbed into the remaining negative exponential.

Thus the exact matched test has exponentially small second
derivatives on a fixed receiving neighborhood of both senders.
Combining this paired small-mark estimate with (5) on the full
remaining stable measure gives

    |P_gray,bad|<=C G(delta^2+k delta^4)+C G exp(-c/p),
    k E_gray,bad<=C G delta^4 R^(-sigma).              (6)

A fixed positive regularizer simply normalizes the near-unit
range, or one may choose epsilon=p^q<=1/H. It does not introduce
a near-zero gray value on this bad block. The proof uses the
actual simultaneous gray source optimum, not the old power-p
gray optimum.

## 5. Positive original gap, same-prior separation and the allocated floor

Add a distant purely transverse balanced two-color block:
original values (1,0) and (0,1), physical coordinates identical,
and masses 1/2-G and 1/2. Assign the whole bad block and the first
good atom label 0, and the second good atom label 1.
Both cohorts have mass exactly 1/2. Their original own defects
are O(G), hence their own means tend to one.

The good block has a fixed positive original-color envelope gap
and zero local physical Fisher/current. Its gray coordinate is
constant at both sources, including its positive regularizer.
Broaden all genuine native collars until their full tail energy
and current are o(G delta^2 k^beta), then separate the blocks
transversely so the complete mixed optimum and currents approach
the independent block values with that same accuracy.

The separation argument in SGP38 Section 5 applies to each fixed
power r_j in {p,eta}. The only changed elementary Gaussian factor is

    int K_(z_j+hL) K_(z_j)^(r_j-1) K_(z_l)^(1-r_j)
      =exp[-r_j(1-r_j)|z_l-z_j|^2/(2p)
                         +(1-r_j)h L.(z_l-z_j)/p].

For fixed p and powers this decays as the transverse separation
grows. The same power-specific cross-affinity bound gives uniform
convergence of the source objective, then strict convexity gives
the unique source optimum. Canonical C2 convergence and bounded
true tails give the full paired stable passage. The actual finite
configuration has one prior and one mixed-power source optimum.

The allocated gray floor cannot rescue (1). Constant-row
reassignment gives int S_g dmu=Bcal_eta(Lh)>=0 at every mark.
The full stable integral is finite for these finite smooth
positive-floor examples. Hence

    P_rem<=P_mix.                                    (7)

This is exactly the floor already spent by MGC; no gray receiving
resource is omitted to obtain the upper bound.

## 6. Full counterexample inequalities

Equations (4)--(7) and the honest approximation choices give

    P_rem+C_E k E_b
       <=C G delta^2[I_sigma(p)+1]+C G k delta^4
                                             +o(G delta^2),
    V_original>=c G delta^2/p.                        (8)

The positive term in (1) has order at least
G delta^2 k^beta. The ratios of the three possible error terms are

    [I_sigma(p)+1]/k^beta ->0,
    delta^2 k^(1-beta)
                      =p^(r-a(1-beta)) ->0,
    p^(1-beta)/(G delta^2 k^beta)
                      =p^(1-beta-b-r+a beta) ->0.     (9)

The first uses the lower bound on a, while the other two are
precisely the chosen interval for r. Thus (8)--(9) contradict (1)
for every fixed a_*>0 and finite C_E,C_D.

For sigma=1, a=1/4, b=7/16 and r=5/32, the intended positive
term has order p^(15/32). The main complement term and the
advertised Cp mass error have order p^(1/2), while the original
current term is O(p^(19/32)log(e/p)). Both k/H and pk^2 vanish,
so the source/gray-copy parameter costs proved in MGC remain
small. It is the independent missing current premise that fails
on this static family.

## 7. What parameter choice escapes this particular obstruction

Within this construction, the conflicting r interval disappears if

    b>=1-beta+a(2beta-1).                             (10)

For every 0<a<1/2, (10) is compatible with the QPW upper bound

    b<1-beta+a beta,

because their gap is a(1-beta)>0. It is also stronger than b>a.
Therefore this counterexample does not eliminate the mixed-power
route. It forces a more careful static premise or a choice of b
in the higher part of the allowed interval.

At sigma=1 and a=1/4, (10) says b>=1/2, while QPW still allows
b<5/8. For example b=9/16 avoids the present family.
This does not prove any remaining-current inequality at that b.

For sigma>=4/3, the current MRS small-mark upper bound cannot be
combined with a<1/2 in this argument. No validity or failure of
the desired estimate in that sector follows from this limitation
of the construction.

## 8. Scope and next action

The result retains the full complementary receiving terms and
tests only ORIGINAL-color Fisher, after the gray's already spent
constant floor is removed. It is therefore a challenge to the
correct remaining mixed interface, not to a stronger gray-Fisher
claim that MGC did not need.

The original temporal native history, source feasibility, actual
cohort birth and geometric stage order remain unbuilt. They may
exclude this static configuration or pay it with a resource not
included in (1). The next concrete action is to inspect the
remaining mixed current at b satisfying (10), and to determine
whether the original native gray ledger supplies a sharper
same-history comparison there.

