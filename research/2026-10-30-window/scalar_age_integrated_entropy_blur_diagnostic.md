# The blur diagnostic can retain an exact positive age integral

Date: 2026-10-30. Proposal and proof: /root/scalar_defect;
the parent independently checked the age-cap and Gaussian comparison.
Status: exact measure-only addendum; independent audit requested.
No actual kinetic law, phase identity or birth-velocity construction is
claimed. RUD's frozen original file is unchanged.

Input read fully: RUD, scalar_recent_entropy_blur_counterdiagnostic.md,
753940e593f56534bca55b411898567d1c499deb.

## AID1. Age profiles and one dominating base measure

Work on the circle with Q=dx. Set a_n=2^(-n-2), n>=1. Choose a
strictly decreasing sequence delta_n->0 satisfying

    delta_(n+1)<=delta_n/2,
    delta_n/a_n<=2^(-n-2).                              (AID1.1)

For each n choose the periodic probability density

    p_n=a_n^-1 1_{fractional_part(m_n x) in [0,a_n)},

where the integers m_n will be chosen below. Define a probability
measure at every age 0<h<=delta_1 by

    mu_h=p_n Q when delta_(n+1)<h<=delta_n,

and its normalized recent average by

    C_delta=(1/delta)integral_0^delta mu_h dh.

This is an EXACT positive age-integral representation. In particular
delta C_delta is increasing as a measure when delta increases. Moreover

    integral_0^(delta_1) dmu_h/dQ dh
       <=sum_n delta_n/a_n<=sum_n 2^(-n-2)<1.

Consequently

    delta C_delta<=Q,       dC_delta/dQ<=1/delta        (AID1.2)

for every delta<=delta_1. Thus even the full accumulated young
population, rather than each cohort separately, is dominated by the
same fixed Q.

## AID2. Fixed-set concentration and tiny observed entropy

Write E_n for the support strip set of p_n and B_N=union_(n>=N)E_n.
Then

    Q(B_N)<=sum_(n>=N)a_n=2^(-N-1),
    C_delta(B_N)=1 for every delta<=delta_N.            (AID2.1)

The binary entropy bound therefore implies KL(C_delta||Q)->infinity
and failure of uniform integrability, with the same fixed-small-set
property as RSE3.

As in RUD2, choose m_n so large that delta_(n+1)m_n>=1 and

    C exp[-4pi^2 delta_(n+1)^2 m_n^2]<=delta_(n+1)^2.

The explicit Fourier calculation in RUD then gives, for every
epsilon>=delta_(n+1),

    KL(p_n*G_epsilon||Q)<=delta_(n+1)^2.               (AID2.2)

If delta_(n+1)<delta<=delta_n, the average C_delta is a convex mixture
of p_j with j>=n. Every such j has delta>=delta_(j+1). Convexity of
relative entropy and (AID2.2) therefore give

    KL(C_delta*G_delta||Q)<=delta^2.                   (AID2.3)

The denominator is still exactly Q=Q*G_delta. The separate observed
entropies are summable at dyadic delta, despite the actual positive
age-integration consistency and raw entropy divergence.

Both mu_h as h->0 and C_delta as delta->0 converge weakly to Q.
Indeed each p_j places exactly mass 1/m_j in every cell of length
1/m_j, and m_j->infinity. The continuous-test modulus estimate from
RUD2 is uniform over all sufficiently large j, hence also over their
convex mixtures.

## AID3. The divergence rate can still be arbitrarily slow

For delta_(n+1)<delta<=delta_n, convexity gives an upper entropy bound
by the same convex mixture of log(1/a_j)=(j+2)log 2. The average
entropy of the complete tail beginning at N is at most

    [log 2/delta_N] sum_(j>=N)
                         (delta_j-delta_(j+1))(j+2)
       =[log 2/delta_N]
                    [delta_N(N+2)+sum_(j>=N+1)delta_j]
       <=(N+3)log 2.                                  (AID3.1)

The equality is finite summation by parts followed by a limit; the
geometric decay in (AID1.1) makes the boundary term vanish. C_delta
mixes a partial p_n contribution with the complete tail N=n+1.
Therefore

    (n+1)log 2<=KL(C_delta||Q)<=(n+4)log 2.             (AID3.2)

The lower bound uses (AID2.1) with N=n and the fact that all mass is
on B_n. For any prescribed Psi(delta)->infinity, choose delta_n
recursively small enough, in addition to (AID1.1), that

    inf_(0<delta<=delta_n)Psi(delta)>=n^2.

Then (AID3.2) gives KL(C_delta||Q)/Psi(delta)->0. The integers m_n
are selected only after the delta sequence, so this choice is fully
compatible with (AID2.3).

## AID4. Precise remaining scope

This strengthens the static diagnostic by retaining the monotonicity
of delta C_delta and a single positive age-integral representation.
It does not specify actual postbirth paths, a common generator, the
Gaussian velocity moment identity, or any stable martingale budget.
It therefore rules out only an inference from these strengthened
BASE-measure facts and blurred entropies to unblurred UI. The actual
phase/source transport structure remains essential and unresolved.
