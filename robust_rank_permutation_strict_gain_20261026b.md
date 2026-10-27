# A strict rank-permutation gain uniform over the full contrast-two class

Date: 2026-10-26. Author/reconstructor:
`/root/alternative_analysis/flatness_independent`.
Status: exact auxiliary example, author checked; independent audit
requested. The example was proposed by `/root/alternative_analysis`;
this author independently verified every interval, marginal mass,
actual-cost comparison and robust-envelope comparison below.

Input read completely: RPA `whole_remainder_rank_permutation_20261026b.md`,
Git `bbe27bedefc71c904113fb83c2c15141ff24bb2e`, and QSR. Unlike RPA5's
single equal-kernel example, this gain holds for EVERY actual pair of
measurable remainder kernels in the entire stated contrast-two class.
It is still one angular test, not a global contracting profile.

## RPG1. Quantiles, bins, and one smooth cost

Set sigma=1 and let the two even remainder densities be

    k_i(w)=kappa_i(w)|w|^(-2),  1<=kappa_i<=2,
    i=0,1.

For their positive tail inverses x_i(q), the exact stable comparison is

    1/q<=x_i(q)<=2/q,   q>0.                           (RPG1.1)

Use the finite band B=[1,101/10] and the three bins

    I_L=[1,11/10],   I_M=[11/10,10],   I_H=[10,101/10].

Endpoints have zero rank measure and may be assigned half-openly.
Their masses are m_L=m_H=1/10 and m_M=89/10. In particular

    q in I_L => x_i(q) in [10/11,2],
    q in I_H => x_i(q) in [10/101,1/5].              (RPG1.2)

Choose any even smooth g with

    -1<=g<=0,  g(0)=0,
    g(z)=-1 for 2/3<=|z|<=2,
    g(z)=0 for |z|<=1/2 or |z|>=3.                 (RPG1.3)

Such a function exists by smooth plateau cutoffs. For example, with
a smooth nondecreasing eta equal to zero on (-infinity,0] and one
on [1,infinity), take

    g(z)=-eta(6|z|-3) eta(3-|z|).

It is smooth also at zero because it vanishes in a neighborhood there.
At the pre-jump relative velocity W=0, evenness gives

    Delta_z g(0)=2g(z) in [-2,0].                   (RPG1.4)

## RPG2. The feasible cross plan and its exact actual cost

Keep the middle bin synchronous in rank, and exchange all low/high
rank mass by the RPA product blocks:

    P_LH=P_HL=1/10,   P_MM=89/10,
    all other P_ij=0.                             (RPG2.1)

Each row and column sum equals its corresponding bin mass. Thus the
two rank marginals remain exactly Lebesgue measure on B; the middle
and the entire outside-band QSR coupling are unchanged. The off-diagonal
product density on each selected rectangle is 10 dq dq'. As in RPA,
each pair is centrally paired and selects the smaller synchronous/
opposite-sign centered cost. No extra marginal intensity is added.

For RPA's finite-proposal SCI implementation, choose its microscopic
cutoff eta<10/101. Then q_+=101/10<eta^(-1), so every rank in B uses
the exact original quantile of both remainders. The band's paired
proposal rate remains 2|B|=91/5. The shared small floor and outside-band
QSR clock remain unchanged; this example introduces no new limiting
process or missing-diagonal cutoff error.

Every low/high pair, in either direction and for either actual kernel,
satisfies the EXACT enclosure

    |x_low-x_high| in [10/11-1/5,2-10/101]
                         =[39/55,192/101] subset [2/3,2]. (RPG2.2)

The lower inclusion is strict because 39/55-2/3=7/165>0;
the upper is strict because 2-192/101=10/101>0.
Therefore its difference centered cost is exactly -2. Every sum
centered cost is at least -2 by (RPG1.4), so the selected cost is
EXACTLY -2 on both entire product rectangles. Their total rank mass
is 1/5, giving selected-bin action

    A_new,selected=-2/5.                            (RPG2.3)

The centered difference already counts the two opposite physical
marks. There is no further factor two to insert in (RPG2.3).

## RPG3. A uniform strict improvement over actual same-rank QSR

On the old HIGH diagonal, at each q in I_H,

    |x_0(q)-x_1(q)|<=1/q<=1/10,
    x_0(q)+x_1(q)<=4/q<=2/5<1/2.

Both alternatives have g-value zero, so the actual high-diagonal cost
is exactly zero for every pair of admissible kernels. On the old LOW
diagonal, the selected cost is at least -2. Hence the old selected-bin
action obeys

    A_old,selected>=-(2)(1/10)=-1/5.               (RPG3.1)

The middle and outside contributions are identical in the two controls.
Consequently, for EVERY actual pair k_0,k_1 in the full contrast-two
class,

    A_new<=A_QSR-1/5.                              (RPG3.2)

This is a uniform actual improvement, not a statement about one
selected equal-kernel pair or independent attainability of rectangular
quantile envelopes. Quantile coherence cannot invalidate it because
the estimate applies pointwise to every actual quantile pair.

## RPG4. The robust upper matrix also improves strictly

The high diagonal robust envelope is zero because all of its admissible
marks lie in the zero plateau just checked. On the low diagonal,
all centered costs are nonpositive, while the admissible witness

    x=y=2/q

has difference zero and sum 4/q>=40/11>3. Both centered costs are
therefore zero. Thus the SAME-RANK robust diagonal envelope is exactly
zero at every low rank as well. Its two selected-bin upper entries
are U_LL=U_HH=0.

By (RPG2.2), both full endpoint-rectangle off-diagonal envelopes are
exactly -2, and so are their product-bin averages:

    U_LH=U_HL=-2.                                  (RPG4.1)

The feasible matrix (RPG2.1) therefore lowers the robust matrix upper
objective by EXACTLY 2/5 relative to the diagonal matrix, with its
middle entry unchanged. The optimized robust LP is no larger than
this chosen feasible objective. This is a rigorous strict improvement
of the robust upper certificate; no sup/inf interchange is used.

The actual guaranteed gain 1/5 and robust-objective drop 2/5 are
different statements. The old actual low-diagonal cost can already
be negative, whereas its rectangular worst-case envelope is zero.

## RPG5. Positive homogeneous kinetic embedding

For any beta in (0,1), choose a smooth positive even profile phi with

    phi(z)=2+g(z) for |z|<=5,
    phi(z)=|z|^beta for |z|>=8,

and a positive smooth interpolation between. On the inner region
phi>=1. At Y!=0 put

    G(Y,V)=|Y|^(beta/2) phi(V/sqrt(|Y|)),
    G(0,V)=|V|^beta.                               (RPG5.1)

This is positive away from the joint origin, smooth there, continuous
at the origin, and obeys G(r^2Y,rV)=r^beta G(Y,V). Near Y=0 with
V!=0 the tail formula makes it exactly |V|^beta, so the absolute value
in Y introduces no seam. The growth beta<sigma=1 makes the full
remainder generator integrable.

At (Y,V)=(1,0), every mark tested in the two selected diagonal bins
and cross rectangles has magnitude at most 4. Hence its centered
phi-cost is exactly its centered g-cost. The uniform actual gain
1/5 and the robust upper-objective drop 2/5 survive unchanged in this
admissible homogeneous cost. Outside and in the middle the two
policies remain identical, so their full finite generator difference
is still the displayed one-angle gain.

## Exact scope

This example proves that finite rank permutations of the entire unequal
even remainder give a genuinely strict, kernel-uniform improvement at
one angle even at full contrast two. It strengthens the scope of the
old RPA5 strict-gain example. It does not establish a global negative
Lyapunov margin, a contracting profile at every angle, or the original
Holder theorem.

In particular, negative action at this angle is not itself a new
qualitative phenomenon: the old QSR already has a uniform reflection
credit on ranks [2,3] for this plateau profile. The new content is the
strict additional actual and robust-envelope gain on the specified
low/high blocks, with all other budgets unchanged.
