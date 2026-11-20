# Audit of small-power Renyi cross-affinity coercivity

Date: 20 November 2026. Auditor: `/root/native_challenge`.
Candidate: `notes/root_small_power_renyi_cross_coercivity.md`, SRC34,
exact Git blob **eeb2c3377312dadf832af70e8aef3509667c2b31**.
Outcome: **NO_GAP_FOUND in the stated positive-channel and conditional
native-application scope.**

The complete candidate was read. The underlying ULR34 source is
`notes/challenge_unrevealed_large_clock_renyi_action.md`, exact blob
**36798783f02a22e0aa7a5b01676a3ffd028d6bb5**, authored by this auditor;
its independent source/conditioning audit is by `/root/duality_bridge`,
`duality_audit_unrevealed_large_clock_renyi_action.md`, blob
**827a669af671199bd027b1f726bf206a37938ad9**. This is an independent
reconstruction of SRC34, not a second independent proof of the ULR
source law. The central SRC inequality was independently derived by
this auditor before reading the candidate's written proof.

## Reconstruction

Let eta=1/(p+1), e=sqrt(a0 a1), E=int e, and Delta be the stated
increment of log T0. For a symmetric probability increment kernel,
translation and reversal preserve dy G(dw), exchange e and e', and
reverse Delta. Hence the measure (e+e')dyG/(2E) is a symmetric
probability measure, and

    E_Pi exp(eta Delta)=1+eta N_G/E.

Also

    sqrt(a0(y)a1(y+Dw))=sqrt(e e')exp(Delta/2).

AM--GM followed by the probability moment inequality with exponent
1/(2eta)<=1 proves S2 exactly. The factor eta N_G, the inverse power
(1-p)/(p+1) in S3, and the factor p+1 are correct.

An equivalent independent route averages the cross term with its
reversal, writes it as sqrt(e e')cosh(Delta/2), and uses

    cosh(c x)<=cosh(x)^c, 0<=c<=1,

which follows from convexity of log cosh and its value zero at zero.
Hölder with respect to the same symmetric pair measure gives the
identical bound. This also verifies that the exponent restriction is
precisely p<=1 for this argument.

S5 is ordinary Hölder on the declared carrier, with exponents
2/(1-p) and 2/(1+p). It introduces no hidden normalization of that
carrier, and remains valid for infinite carriers whenever the displayed
two integrals are finite. Retaining a finite original large-mark band
is one straightforward application. No estimate with a different
source measure follows from it.

The two-state swap has E=2sqrt(epsilon), J_G=1+epsilon, and the exact
displayed N_G. For p<1 its exponent 1/2-eta is negative. It is correctly
presented as a functional calibration, not a native kinetic family.

## Gaussian comparison and limitations

For Gaussian G=P_t, self-adjointness and the semigroup identity give

    J_G=<P_(t/2)sqrt(a0),P_(t/2)sqrt(a1)>.

Jensen bounds this by H(P_(t/2)a0,P_(t/2)a1), and common Gaussian data
processing bounds that by H(P_t a0,P_t a1). The direction is correct.
The semigroup square root is necessary for this stated argument; the
candidate correctly excludes the analogous assertion for arbitrary
symmetric kernels. Thus SRC does not silently convert an upper bound
for J_G into one for Gaussian-smoothed density overlap.

The inverse-overlap estimate is a substantial strengthening for p<1,
but a native use still needs a lower bound on this PARTICULAR
square-root cross affinity, a uniform upper budget on its SAME ULR
action, and a kinetic spatial transfer. Concentration of the output
densities and purely spatial colour separation remain genuine stated
obligations. The earlier p>2 absolute-history summability is not being
used outside its range.
