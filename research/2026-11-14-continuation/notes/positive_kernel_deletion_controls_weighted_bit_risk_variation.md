# Positive kernel deletion controls weighted bit-risk variation

Date: 2026-11-14 UTC. Author: /root/repo_setup.
Abbreviation: **KDL**, version 1.
Status: positive exact fixed-snapshot variation bound for the ACTUAL
unnormalized likelihood. No physical-time or full-mark telescope is
asserted. Independent audit requested.

The lower-age parameter of IRA deletes a positive kernel rather than
running a conservative semigroup. For a fixed coefficient label this
has a useful consequence: the total variation of its weighted bit-risk
potential is paid by the decrease of the SAME unnormalized bit risk.
The actual terminal weight and native ground may be retained.

## 1. General decreasing positive likelihood

Fix a finite latent measure mu, including an immutable I in {0,1}, and
one fixed coefficient label q with lambda<=q<=Lambda. Let K_a(zeta,F)>0
be a differentiable family of finite likelihoods on a finite parameter
interval [a_0,a_1], satisfying

    partial_a K_a=-H_a,       H_a>=0.                (KDL1)

All latent laws, q, output coordinates, and any normalization declared
fixed are held fixed during this derivative. Assume the displayed
finite-interval integrals are legitimate; one can first work with
bounded likelihoods and then use positive cutoff passage. Set

    p=int K_a dmu,       n=int I K_a dmu,
    u=n/p,              c=Cov_(K_a mu)(I,q|F),
    R(a)=int dmu int K_a(I-u)^2dF,
    J_q(a)=int dmu int q K_a(I-u)^2dF.               (KDL2)

These are UNNORMALIZED masses. In particular no division by the
varying total observation mass is implicit. The posterior is the same
unweighted u in R and J_q. Positivity gives

    lambda R(a)<=J_q(a)<=Lambda R(a).                (KDL3)

## 2. Exact derivative and total variation

The optimized Brier envelope has the exact derivative

    R'(a)=-B_I(a),
    B_I(a)=int dmu int H_a(I-u)^2dF>=0.              (KDL4)

For the weighted potential the posterior response remains. Direct
differentiation, equivalently IAG's forced four-moment identity, gives

    J_q'(a)=-int dmu int H_a
                          [q(I-u)^2-2c(F)(I-u)]dF.  (KDL5)

For a bit, rho=u(1-u)<=|I-u| at BOTH possible values of I. Also
|c|<=(Lambda-lambda)rho. Thus the full test, including its posterior
response, satisfies

    |q(I-u)^2-2c(I-u)|
                   <=[Lambda+2(Lambda-lambda)](I-u)^2.

Consequently

    |J_q'(a)|<=[Lambda+2(Lambda-lambda)]B_I(a),
    Var_[a_0,a_1](J_q)
       <=[Lambda+2(Lambda-lambda)][R(a_0)-R(a_1)].    (KDL6)

This is a total-variation estimate, not just an endpoint bound for a
possibly oscillating potential. Arbitrary correlations among I,q and
the latent state are allowed. The proof retains the same output
posterior throughout and uses no sign of c.

The likelihood may more generally be a decreasing measure-valued
family. Applying the same estimate first to finite positive deletion
steps (or positive smooth parameter approximations) yields the
corresponding bounded-variation statement when all masses are finite.
The differentiable formula above is sufficient for the application
below and does not require that extension.

## 3. Actual IRA lower age, with finite positive floors

Fix an actual physical snapshot, tau>0, z=log(tau_*/tau), Gaussian
sample, and coefficient label, exactly as in IAG. Keep z fixed. Use

    mathsfK_a=g(V)K_a(W-V)k(W)/(z tau^d),
    W=(F-X-epsilon Z)/tau,
    K_a(y)=int_a^infinity p_b(y)db/b.                 (KDL7)

The actual terminal k confines the otherwise infinite reference mass.
For every 0<a_0<a_1<infinity the observation is finite and

    partial_a mathsfK_a
       =-g(V)k(W)p_a(W-V)/(a z tau^d).              (KDL8)

This is a positive deletion kernel. KDL4--6 apply DIRECTLY, without
rewriting the amplitude derivative through an output stable generator.
Thus the terminal commutator in IAG is not needed for this particular
fixed-snapshot variation estimate. The full stable density and all its
tails remain in KDL8.

The same argument works for a finite upper reference age b_*>a_1,
with K_(a,b_*) and its actual finite mass. It also works for a genuine
finite physical cutoff kernel whose positive lower-age derivative
has been established; no cutoff kernel is presumed to have that
property without its actual semigroup definition.

If desired, after proving the bound on every finite positive interval,
one may send a_1 upward using the monotone finite observation masses.
For the actual confined IRA likelihood R(a_1) tends to zero by
dominated convergence, so Var_[a_0,infinity)(J_q)<=C R(a_0). No
unconfined infinite-mass kernel is assigned a finite risk here.

## 4. Normalization and chronology are real restrictions

If the likelihood is instead multiplied by a varying deterministic
factor c(a)>0, its common posterior stays unchanged but its risks are
multiplied by c(a). Their derivatives contain c'(a)R and c'(a)J_q.
For example changing IRA's normalization to z(a)=log(A tau_*/a)
adds exactly R/[a z(a)] and J_q/[a z(a)], respectively. KDL6 applies
to the underlying decreasing likelihood; it does not erase these
extra scalar normalization terms.

Likewise KDL6 holds for ONE fixed q during each fixed-snapshot
comparison. It may be used separately for different bounded q labels,
but the infinite stable mark measure does not allow summing infinitely
many unweighted copies of the right side. RQB/IAG's marked-amplitude
diagonal remains unresolved.

Finally a=A tau along the physical experiment is a different path:
the physical population, ballistic output coordinates, actual sources,
normalization, and coefficient labels change. KDL6 introduces no
derivative of a merely measurable q and does not turn its fixed-snapshot
variation into a physical-time telescope. The original terminal-ground
reaction and the IAG physical/output mismatch remain to be estimated.

Exact inputs: IAG v2 `307e76b86c07e61a57a6605420b1705007251734`;
RQB `cca0809e068ad19cc8c37c98636bd783d3a1f98a`.
The general proof is self-contained in KDL1--6.

Provenance: derived here while checking the direct IRA amplitude
derivative; /root independently reconstructed KDL4--6 and requested
the explicit normalization, finite-prefix, and fixed-label scope.
No authoritative target resolution is claimed.
