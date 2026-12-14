# Audit of the effective-height Gaussian bridge

Date: 23 November 2026 UTC. Reviewer: `/root`.
Source: GBF37, `../notes/challenge_effective_height_gaussian_bridge_fisher.md`,
Git blob `5dbd13c471136738fe1439a6da5b4061959399d9`.
Verdict: **PASS for the exact identities and fixed positive-floor scope.**
The nonlinear coercivity inequality G21 remains an open premise.

I read the complete source and reconstructed its calculations, using the
already read PJB, NRV, HGM, GFI and LCP interfaces only in their stated
scopes. This audit was not part of the shared derivation credited by the
source. It is a written audit, not formal verification.

## Effective height and the actual decision

Direct differentiation of `Z=(u^k+e)^(p/2)` gives G2, including both
terms in its bracket. At `kp>=2` it is convex up to the endpoint `u=0`.
The substitution into the loss gives G1 exactly; no physical source,
receiving value, or original scalar height price is altered.

The Hessian determinant of the monomial `Z^m f^(2-m)` is
`m(m-2)Z^(2m-2)f^(2-2m)`. Both diagonal terms are positive for
`m>2`. This verifies joint convexity, together with the quadratic term.
The chain rule for a finite Bregman gives G4 with both additional
remainders. The decision remainder has no sourcewise sign, but its
coefficient has conditional mean zero under the ORIGINAL output
posterior. The receiving decision remainder is independent of that
hidden source, so its cancellation for a constant row is valid. The
source-dependent residual row does not enjoy this cancellation.

At the actual optimum, `E(Z^m|y)=f^m`. This gives G8--G10 directly:
the conditional Hessian is `2m(1-p)=2(m-2)`, and the copy Fisher is
`2(m-2) int P |L^T grad f|^2`. This is not a pointwise Hessian identity.
For a finite covariance copy the physical height is fixed, and the
same old Euler cancellation proves G7 with the actual new decision.

## All-mean relaxation and the positive commutator

The sourcewise minimum in G11 is taken only after the common Gaussian
has been integrated. Differentiating its scalar power gives the stated
minimizer and the coefficient `p(m-1)=2-p`. The two uses of
`int Z^m B dmu=int P f^2` then give exactly
`I+(1-p)I_w-(2-p)Ccal_w`.

The perspective `a^q b^(1-q)` is convex for `q>1`, so G12 has the
claimed sign. After Fubini its source weight becomes
`P f^m f^((2-m)q)=P f^q`; the other exponent is `gamma=2-q`.
The lower bound in G13 follows by subtracting its square and applying
weighted arithmetic-geometric mean to
`p t^2+2(1-p)t >=(2-p)t^(2/(2-p))`. Thus all quantities in G13
are nonnegative, including for noncentral receiving means. The
receiving relaxation can still lose a useful cap improvement.

## Gaussian bridge and its endpoint ledger

Let `L_G=(1/2)Gamma:D^2`. Differentiating
`K_(1-s)[a_s^q b_s^(1-q)]` produces minus its convex Hessian
quadratic form. Integrating from zero to one gives exactly G15,
including its coefficient `q(q-1)/2` and the original weighting
`A_s=K_(1-s)nu`. The factor is not the covariance of a resampled
particle law.

The mass and endpoint statements G16 follow by the Gaussian semigroup
identity. Multiplying the two Gaussian kernels at an intermediate
point gives conditional mean `s z+(1-s)y` and covariance
`s(1-s)Gamma`, so the displayed bridge orientation is correct.

For the Fisher derivative, put `g=log a_s` and
`mathcal L^g=L_G+Gamma grad g . grad`. Direct differentiation gives
`(partial_s-mathcal L^g)|L^T grad g|^2`
equal to minus the Hessian square in G18. The density
`rho=A_s a_s` satisfies `partial_s rho=-(mathcal L^g)^*rho`.
This verifies the integration cancellation explicitly; there is no
unpaid gradient of `A_s`. It also confirms the negative sign in G18.

At the initial endpoint, weighted Gaussian Cauchy gives
`|grad K_s a|^2/(K_s a) <=K_s(|grad a|^2/a)` in the stated directions.
After integration against `A_s`, the semigroup property bounds the
Fisher by its initial value. Local smooth convergence and Fatou give
the matching lower limit. LCP gives the required initial integrability
at fixed parameters. At the final endpoint, Gaussian convolution for
`s>=1/2` gives globally bounded derivatives and uniform convergence;
the bounded, uniformly continuous final test may be paired with the
weak convergence `A_s -> nu`, without a source-position moment.
These facts justify G19 and the integrated equality G20.

## Scope that must remain visible

The proof is at fixed `p,e>0` and positive covariance. Uniform passage
to an unfloored objective needs its own argument if used. The constants
in a prospective coercivity theorem are not supplied by these
identities. In particular, G20 retains `Fcal_L(1)`; it cannot be
discarded. For an exponential test its Hessian dissipation vanishes,
illustrating why that endpoint needs a separate mean or Young estimate.

The finite-shift perspective weight in G15 differs from its unshifted
weight in G20. Neither Gaussian-fiber variance nor mass alone bridges
that difference. The source-dependent selected row, signed material
price, native endpoint constants, and legal parameter order also
remain separate. Nothing in this audit establishes G21 or enlarges
the repository's proved regularity sector.
