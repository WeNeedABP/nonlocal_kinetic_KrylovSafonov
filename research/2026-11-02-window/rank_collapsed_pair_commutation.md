# Full entropy commutation on collapsed pressure, and its exact limits

Date: 2026-11-02. Author: /root/rank_source, with an independent
normalization check and the monotone-kernel warning from /root.
Status: new algebraic consequence of the audited PPA/TEC identities.
It does not close the actual-source or receiving-trace obligation.

## CPC1. The collapsed pair identity

Retain the actual scalar bounded-jump H6 whole-graph scope of PPA,
MEC and TEC. The pressure-pair measure lambda_y is the FULL symmetric
ordered-pair law, has no diagonal mass, and has total sigma_y. Write

    ell_eta=integral [eta(v')-eta(v)]/(v'-v) dlambda,
    I_eta=integral [v' eta(v)-v eta(v')]/(v'-v) dlambda.

On the collapsed pressure set

    E_col={J=0, sigma=1},

MEC gives DG=0, Dz=diag(0,1), and

    grad c_eta=(-ell_eta,I_eta)

for every compact smooth velocity entropy eta. In particular the
source term G_eta alpha vanishes on THIS collapsed component. The
other J=0 component has sigma=0 and no pair measure.

TEC's full two-entropy Jacobian identity therefore gives, almost
everywhere on E_col,

    I_eta ell_zeta-ell_eta I_zeta
       =integral [eta(v)zeta(v')-eta(v')zeta(v)]/(v'-v)
                                                       dlambda. (CPC1)

Take a countable dense family of compact C1 tests first, so the
exceptional chart set is common, and then extend by the secant bounds
and the available pressure-label moments. CPC1 is a decomposability
identity for the antisymmetric divided-gap kernel. It is stronger
than a mere velocity endpoint statement, but no inverse-gap integral
or finite signed velocity measure is being asserted.

## CPC2. Four separated velocity blocks satisfy a Plucker relation

Let eta_i>=0, i=1,2,3,4, be compact smooth tests whose supports are
strictly ordered and separated from left to right. For i<j set

    k_ij=integral eta_i(v)eta_j(v')/(v'-v) dlambda(v,v').

Only the orientation v in supp(eta_i), v' in supp(eta_j) contributes
to this definition. The gap is bounded away from zero, so k_ij is
finite and nonnegative. Since lambda is the full symmetric law,
CPC1 says

    I_i ell_j-ell_i I_j=2 k_ij.                    (CPC2)

The determinant identity for four vectors (I_i,ell_i) in R^2 gives

    k_13 k_24=k_12 k_34+k_14 k_23.                 (CPC3)

The factors of two cancel. In particular two nonzero separated
crossing blocks force at least one of the two other pair products
on the right to be nonzero. Arbitrary independent assignment of
four-block pressure masses is incompatible with the full entropy
family on E_col.

The same statement holds for separated bounded Borel velocity
blocks, interpreted by approximation in the finite pair marginal.
There is no need to pass I_i or ell_i separately to discontinuous
tests: first pass each finite separated k_ij in CPC3, using regularity
of the finite pair measure and the fixed separation of the blocks.

## CPC3. A large class of positive kernels satisfies the identity

The identity does NOT force a single pair or even a single
variance-weighted posterior product. To see its algebraic scope, let
gamma be a finite positive compactly supported velocity measure,
and let r be bounded and nondecreasing on that support. Put

    gamma_0=integral dgamma, gamma_v=integral v dgamma,
    gamma_r=integral r(v) dgamma,
    gamma_vr=integral v r(v) dgamma,
    Z=2(gamma_0 gamma_vr-gamma_v gamma_r)>0.

Define the full symmetric probability pair law

    dlambda(v,v')
      =[(v'-v)(r(v')-r(v))/Z] dgamma(v)dgamma(v'). (CPC4)

It is nonnegative and has no diagonal mass. Direct expansion gives

    ell_eta=(2/Z) integral eta(v)[gamma_0 r(v)-gamma_r] dgamma(v),
    I_eta=(2/Z) integral eta(v)[gamma_vr-gamma_v r(v)] dgamma(v).

Substituting these expressions shows CPC1 for every bounded test:
the determinant of the two coefficient vectors is Z/2, exactly the
normalization in CPC4. In particular taking r(v)=v gives the familiar
variance-weighted product law. General increasing r gives many
further examples.

A star law concentrated on pairs (u,v) and (v,u), with arbitrary
positive off-diagonal partner measure, also satisfies CPC1. Indeed
I_eta=eta(u)-u ell_eta, and both sides reduce to
eta(u)ell_zeta-ell_eta zeta(u). Such a star may have infinite
integral |v-v'|^{-1} dlambda. Thus CPC1 alone does not pay a tagged
finite-current or unweighted-count bound.

## CPC4. Even a positive divided-square kernel need not give one posterior

At finite physical Gaussian observation, lambda_e/(v-v')^2 is a
positive rank-one posterior product. Its limit cannot simply be
identified with a finite kernel on the diagonal; that passage would
need an inverse-square bound. Even if an additional argument paid
positive-semidefiniteness of such a limiting kernel, decomposability
would still not force rank one.

Here is an explicit algebraic calibration retaining both positivity
and CPC1. Take gamma with positive atoms at four distinct points
v_1<v_2<v_3<v_4 in (-1,1), choose c>1 and epsilon>0, and set

    r(v)=v+epsilon/(c-v),   f(v)=1/(c-v).

Then

    [r(v')-r(v)]/(v'-v)=1+epsilon f(v)f(v'),

so CPC4 has

    dlambda/(v-v')^2
      =Z^{-1}[1+epsilon f(v)f(v')] dgamma dgamma'. (CPC5)

CPC5 is the sum of two positive rank-one kernels. It is genuinely
rank two. Since lambda forgets diagonal kernel values, rank two by
itself is not enough to exclude a different diagonal completion to
one posterior product. The four distinct atoms also pay that point:
write k_ij=1+epsilon f_i f_j for i!=j. Then

    k_12 k_34-k_13 k_24
        =epsilon(f_2-f_3)(f_1-f_4)!=0.

Every rank-one product would have this off-diagonal minor equal to
zero. Thus no choice of diagonal values makes this pair law a
single variance-weighted posterior product.
The law itself is a convex mixture of two ordinary variance-weighted
posterior pair laws, obtained by normalizing gamma and f gamma;
their mixture weights are their respective total unnormalized
pair masses. Both weights are positive if those normalized measures
have positive variance. Nevertheless CPC1 holds exactly because
r is increasing and CPC4 applies.

This is only a velocity-pair algebra calibration. No actual kinetic
law, source chronology, or convex potential realizing it is asserted.
Its purpose is to rule out an unsupported rank-one or single-posterior
conclusion from full entropy commutation, even after an additional
positive-kernel passage were available.

## CPC5. What remains useful for the source route

The four-block relation CPC3 is a new exact restriction on the
collapsed receiving pressure. USP identifies an actual recent-source
pair as (u_0+w,u_0) at its initial rank-displacement scale. TEC shows
that pairs with both endpoints below the threshold are exactly the
remaining entropy leakage. CPC3 can constrain simultaneous source
and leakage blocks only when they are compared in the SAME receiving
pair measure at the SAME chart point. Source-Palm probability limits
do not by themselves identify that pointwise disintegration or make
the source-cohort restriction normal.

Thus this identity does not erase TEC's lower--lower leakage, does not
repair TTC's tagged commutator, and does not prove the requested whole-
graph exclusion or the original regularity theorem. A legal actual-
source comparison at the receiving measure remains necessary.

## Sources

- PPA, rank_pressure_pair_anchor.md: complete compact-entropy lift.
- MEC, rank_physical_minty_entropy_current.md: the two collapsed
  inverse-chart components and their exact derivatives.
- TEC, rank_threshold_entropy_curve_identity.md, core identities
  audited at c4c5d1b2b1ef1abc9ca39ef7848c44734756f6fc: the full
  two-entropy Jacobian and full symmetric pair convention.
- USP: universal actual source pair trace, with its probability and
  localized Lr distinctions retained.
