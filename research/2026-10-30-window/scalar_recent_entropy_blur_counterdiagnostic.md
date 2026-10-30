# The correct blurred denominator still does not pay recent-base entropy

Date: 2026-10-30. Joint proposal: /root and /root/scalar_defect.
Author and reconstruction: /root/scalar_defect.
Status: exact measure-theoretic counterdiagnostic, author checked;
independent audit requested. This is NOT a kinetic law or a counterexample
to the research target.

The parent proposed periodic thin strips to test the remaining NPE-to-RSE
transfer. The construction below also reproduces RSE's stronger fixed-small-
set concentration, its 1/delta density cap, and a common weak base limit.
Even with the CORRECT fixed denominator, independently blurred entropies
at width delta can be O(delta^2) while unblurred entropies diverge as slowly
as prescribed. Thus a source/velocity identity beyond those base-measure
facts is necessary for this route.

Inputs: RSE, scalar_recent_source_entropy_concentration.md,
27cfa85826d82e1dcf1447a959f7dddaac580156; NPE,
scalar_noisy_position_relative_entropy.md,
0629e97dc8f3dc0944b6c9b93819b0eb84f92ed8. Both proofs are read in full.

## RUD1. An explicit family with one reference probability

Work on the unit circle T=R/Z with uniform probability Q=dx. Choose
positive a_n with sum_n a_n<infinity and a_n->0; for example
a_n=2^(-n-2). Choose a strictly decreasing sequence delta_n->0 such that

    0<delta_n<=a_n,             delta_(n+1)<delta_n/2.

How rapidly delta_n decreases will be specified below. For each n choose
an integer m_n, to be made sufficiently large, and let

    E_n={x in T: fractional_part(m_n x) is in [0,a_n)},
    p_n(x)=a_n^(-1) 1_(E_n)(x).

The set E_n has exactly Q measure a_n and p_n is a probability density.
For delta_(n+1)<delta<=delta_n define P_delta=p_n dx. Then

    0<=dP_delta/dQ<=1/delta,
    KL(P_delta||Q)=log(1/a_n).                         (RUD1.1)

Indeed delta<=delta_n<=a_n. No monotonicity of the supports E_n is needed.

Define the FIXED Borel sets B_N=union_(n>=N) E_n. They satisfy

    Q(B_N)<=sum_(n>=N) a_n ->0,
    P_delta(B_N)=1 whenever 0<delta<=delta_N.           (RUD1.2)

Thus this example has the fixed-set concentration from RSE3, with all
mass rather than only a positive fixed fraction. In particular it fails
uniform integrability, not just a sufficient entropy criterion for UI.

## RUD2. Arbitrarily small entropy after observation at width delta

Let G_epsilon be the wrapped centered Gaussian of variance epsilon^2.
Its k-th Fourier coefficient is exp(-2pi^2 epsilon^2 k^2). The Fourier
coefficients of p_n vanish unless k is a multiple of m_n. At k=j m_n,

    phat_n(j m_n)=a_n^(-1) integral_0^(a_n) exp(-2pi i j z)dz,
    |phat_n(j m_n)|<=1.                                (RUD2.1)

The constant coefficient equals one. Plancherel therefore gives

    ||p_n*G_epsilon-1||_2^2
       <=2 sum_(j>=1) exp(-4pi^2 epsilon^2 m_n^2 j^2)
       <=C exp(-4pi^2 epsilon^2 m_n^2),                 (RUD2.2)

whenever epsilon m_n>=1, with a numerical C. The inequality
log z<=z-1 implies KL(f dx||dx)<=||f-1||_2^2 for every probability
density f with finite right-hand side. Choose m_n so large that

    delta_(n+1) m_n>=1,
    C exp(-4pi^2 delta_(n+1)^2 m_n^2)<=delta_(n+1)^2.

Then for ALL delta_(n+1)<delta<=delta_n, taking epsilon=delta proves

    KL(P_delta*G_delta || Q*G_delta)
          =KL(P_delta*G_delta || Q)<=delta^2.            (RUD2.3)

The denominator here is exactly the same fixed Q as in the unblurred
entropy, since Q*G_delta=Q. In particular

    sum_(j>=j0) KL(P_(2^-j)*G_(2^-j)||Q)<infinity.       (RUD2.4)

The observation errors are quantitatively smaller than NPE's O(delta)
bound. Summability of separate observation entropies therefore cannot
alone repair the missing unblurred entropy bound, even when no reference
measure mismatch remains.

For completeness, P_delta converges weakly to Q. On each of the m_n
cells of length 1/m_n, p_n has mass exactly 1/m_n. Hence for every
continuous test phi,

    |integral phi dP_delta-integral phi dQ|
                       <=2 modulus_phi(1/m_n)->0.       (RUD2.5)

The chosen m_n tends to infinity. This weak limit is compatible with
(RUD1.2): the fixed small sets B_N need not have negligible boundaries.

## RUD3. Entropy divergence may be arbitrarily slow

Let Psi(delta) be any positive function with Psi(delta)->infinity as
delta->0. It need not be monotone. Choose delta_n recursively so small
that, in addition to the conditions above,

    inf_(0<delta<=delta_n) Psi(delta) >= n log(1/a_n).

This is possible by the definition of divergence to infinity. For
delta_(n+1)<delta<=delta_n, (RUD1.1) then gives

    KL(P_delta||Q)/Psi(delta)<=1/n ->0.                (RUD3.1)

At the same time KL(P_delta||Q)=log(1/a_n)->infinity.
The periods m_n can be selected after both delta_n and delta_(n+1)
are chosen, so (RUD2.3) is unaffected. For example the entropy can
diverge while remaining o(log log(e^e/delta)), or slower than any
other specified diverging comparison function.

## RUD4. Exact scope of the obstruction

The example simultaneously has a fixed reference probability Q, a
common weak limit Q, the recent-cohort cap p_delta<=1/delta, fixed
arbitrarily Q-small sets carrying all sufficiently late mass, and
summable O(delta^2) Gaussian-observed relative entropies against Q.
It disproves an abstract inference from these base-measure properties
to unblurred UI or a uniform unblurred entropy bound.

It does not contain an actual stable jump process, a cohort semigroup,
a bounded self-source, a common affine velocity hyperplane, or RSE's
full moment-matrix birth identity. None of those properties is claimed.
Those are precisely the additional dynamics that could still rule out
this concentration in the intended application. The result does not
refute NPE, RSE, spatial absolute continuity for the original class,
or the original Holder problem.

The next useful transfer must use such an actual phase/source property
or resolve the measurable normal below the independent observation
scale. Improving only the separate blurred KL bound, even after fixing
its denominator, does not suffice.
