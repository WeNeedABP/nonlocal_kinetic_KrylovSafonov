# Independent audit of the actual residual maximizer modulus

Date: 2026-11-02. Auditor: /root/signed_current.
Candidate read in full:
`direct_residual_maximizer_modulus.md`, frozen Git blob
`1b12be90fd3cb45a5b3dbb1aea937862e3649968`.

Verdict: **NO_GAP_FOUND in RMM1--5 under their stated full receiving-
energy hypothesis and the local availability of the maximizers used.**
The PDE payment and the nonquadratic spatial/temporal debts remain
explicitly conditional in RMM6. This is not an audit of a target proof.

## 1. Reconstructed maximizing and cone algebra

Writing p=2B(v-c), the trial v at c+h gives

    g(c+h)-g(c)>=p.h-B|h|^2.

The trial v' at c+w gives

    g(c+w)-g(c+h)
      >=2B(v'-c-h).(w-h)-B|w-h|^2.

Adding these and expanding all cross terms gives exactly

    g(c+w)-g(c)
      >=p.w-B|w|^2+2B(v'-v).(w-h).

The source maximum bounds F(v+w)-F(v) from above by p.w+B|w|^2.
Their difference is therefore the displayed RMM2.3, with both quadratic
penalties present. On e.w>=3|w|/4 and |w|>=4|h|, its linear term is at
least BA|w|. If |w|<=A/8, subtracting 2B|w|^2 leaves at least
3BA|w|/4, so the claimed BA|w|/2 is valid with room to spare.

The factor exp(-L) follows from inf F<=g<=sup F. The positive angular
cone then gives radial exponent -sigma after multiplying the defect's
linear |w| factor by |w|^(-n-sigma) and polar volume. In dimension one
the positive direction has counting mass one, hence k_1=1/2 as stated.

## 2. Uniqueness, powers, and the critical logarithm

For two maximizers at the same center the lower radial endpoint is zero.
The integral of rho^(-sigma) diverges precisely for sigma>=1. Thus
finite actual energy excludes two distinct attained maximizers there.

For gamma=sigma-1 in (0,1), exact integration gives

    E>=k A[(4delta)^(-gamma)-8^gamma A^(-gamma)]/gamma.

RMM1's bound A<=1+2sqrt(L/B) on delta<=1 yields RMM3.1 after treating
A<=32delta separately. Only the source center's energy is needed.
At sigma=1 the integral is log[A/(32delta)]. Splitting at A=sqrt(delta)
and delta=32^(-4) verifies both constants in RMM4.2 and the stated
logarithmic-modulus form. No conclusion at sigma<1 was imported.

The asserted C^1 envelope consequence is valid on an open family where
the required maxima are attained and the energy bound is uniform. One
can avoid an unqualified form of Danskin's theorem for merely bounded
F: H* is finite convex, each actual maximizer is a subgradient, and at
its almost-everywhere differentiability points that maximizer equals
the gradient. The proved continuous modulus extends this gradient and
therefore makes H*, and then g, continuously differentiable. Uniqueness
of an attained maximizer alone, without the surrounding modulus or an
upper-semicontinuity hypothesis, would not be a sufficient general
Danskin argument. The candidate has the stronger modulus available.

## 3. The Fenchel identity and its conditional improvement

Expanding the proposed Fenchel gap gives

    B|v-c|^2-F(v+w)+g(c+w).

The actual equality F(v)-B|v-c|^2=g(c) converts this exactly to r(c,w).
No convexity of H was used. If H is additionally globally m-strongly
convex, the receiving minimizer gives the usual m/2 squared-distance
lower gap, hence RMM5.2 with constant 2exp(L)/(lambda m).

For two centers separated by r, integrate the squared triangle
inequality through a common ball of volume comparable to r^n. The
pointwise fractional energy at each of the two centers bounds the two
integrals by C r^(n+sigma) times its own energy. This proves the stated
C^(sigma/2) modulus under the uniform energy and strong-convexity
hypotheses. Strong convexity is not a consequence of the kernel bounds.

## 4. Scope qualification for a local receiving test

The proof uses the receiving comparison on the entire cone
4delta<=|w|<=A/8. Thus a QLE upper test defined only on a local receiving
domain pays exactly the part of this cone that lies in that domain.
For the globally written E(c), its claimed domination by a test energy
requires that the test dominate g on every receiving point used by that
energy. Alternatively one must truncate the radial upper endpoint to
the available receiving radius and adjust the harmless coarse constants.
The direct RMM theorem assumes the full E(c), so this is an application
qualification, not a defect in its cone or modulus proof.

The fixed positive logarithmic floor, its oscillation L, and the actual
energy payment remain part of the constants. This audit supplies no
uniform passage in that floor and no physical x regularity.
