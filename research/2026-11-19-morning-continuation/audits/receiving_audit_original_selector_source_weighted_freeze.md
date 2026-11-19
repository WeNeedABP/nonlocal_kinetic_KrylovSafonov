# Independent audit: original-selector source-weighted spatial freezing

Date: 2026-11-19 UTC. Reviewer: /root/receiving.
Target: ../notes/native_original_selector_source_weighted_freeze.md
Frozen Git blob: 7f2c7430ce2336c6fae9481dc4f597302ba64546.

Verdict: **NO_GAP_FOUND in the stated sigma<2/3 original-law
comparison scope.** No common-mass or unrestricted target claim follows.

I read the complete target note and checked its new estimates against
the previously fully read FSR, UGL, ZBU, SFL, and NDF interfaces. This
review specifically reconstructs the vanishing height factor, full
outer tail, temporary likelihood stop, and source-duration exponents.

## 1. Exact radial estimate and the absence of an added constant in U

Let beta=1-kappa and eta=2beta-sigma. The small-mark square-root metric
bounds give both

    |a_w|+|a'_w| <= C[(sqrt(u)+d)r+r^2],
    |a'_w-a_w| <= C[d sqrt(u)+dr+d^2].

For r<=d, the selector's absolute-amplitude bound leaves
sqrt(u)r^beta+O(d r^beta). For r>=d, its derivative bound leaves
d sqrt(u)r^(-kappa)+O(d r^beta). Thus OSF6 follows, including u=0,
without replacing sqrt(u) by sqrt(1+u).

The first term's radial integral has two independent bounds:

    I <= C u d^(2beta-sigma),
    I <= C u^[sigma/(2beta)].

For the second, when u>=1 split at u^(-1/(2beta)); when u<=1 the
uncapped C u bound is smaller. Interpolating with weight theta/eta
gives exactly

    I <= C u^[(sigma+theta)/(2beta)] d^theta.

The other small-mark term is O(d^2), hence O(d^sigma) for d<=1.
All radial integrals converge because 2beta>sigma and kappa+sigma>0.

For |w|>1, the complete second-difference difference is bounded by
C d(sqrt(u)+|w|), including the center term and both large receivers.
The regularizer is constant epsilon. Its capped squared tail is

    C min(1,u d^2) + C int_1^infinity min(1,d^2r^2)r^(-1-sigma)dr
       <= C min(1,u d^2)+C d^sigma.

Since 0<gamma<1 and 2gamma>theta, the first term is at most
u^gamma d^theta. This proves OSF4 with U^gamma itself. There is no
hidden (1+U)^gamma term and no omitted large receiver.

Uniform upper and lower rate bounds convert the rate-square bound
to both directional rate entropy bounds by the scalar quadratic
comparison for a log(a/b)-a+b on a compact positive interval.

## 2. Parameter and moment arithmetic

The displayed restrictions imply

    gamma=(sigma+theta)/(2beta)<1,
    theta/(1-gamma)=2beta theta/(2beta-sigma-theta)<sigma

if and only if theta<sigma(2beta-sigma)/(2beta+sigma). This is exactly
the strict range in OSF1.

The actual even-row maximal estimate gives
P(sup_(r<=u)|D_r|>d)<=min(1,C u^(1+sigma)d^(-sigma)).
Consequently its p moment for p<sigma is O(u^[p(1+1/sigma)]).
For the truncated critical sigma moment, integrating the tail from
u^(1+1/sigma) to one yields the explicit logarithm
O(u^(1+sigma)log(e/u)). An untruncated critical moment is not used.

Hölder with exponents 1/gamma and 1/(1-gamma) then gives

    E[1_live U^gamma |D|^theta]
       <= (E[1_live U])^gamma (E|D|^[theta/(1-gamma)])^(1-gamma)
       <= C B_(s+u)^gamma u^[theta(1+1/sigma)].

The original stopped nonnegative source controls the live height
under the same actual law. No independence of U and D is assumed.

## 3. Reference law and the temporary stop

At one fixed classical stage, U is locally bounded and the full
selector has finite locally bounded square action to the midpoint
in this sigma<2/3 range. Height-modified rows therefore give
consistent stopped likelihood laws. The increasing local
construction cannot explode: a bounded velocity path stays in a
compact set along the prescribed deterministic ballistic reference
path, while the uniform upper-row maximal estimate prevents escape
to infinity in finite time. Stopped uniqueness identifies the
pasted family, and well-posedness for all births gives the required
consistent strong Markov reference. This remains a fixed classical
stage construction, not a uniqueness assertion for a later rough
weak limit.

For P_N, before the temporary stop one has U<=N and |D|<=1, so the
reference-point height is bounded by (sqrt(N)+C_Q)^2. The full
likelihood action bound is therefore deterministic on this stopped
piece. Evenness makes the symmetric compensated drift zero on every
finite annulus and in its stated limit.

After the temporary stop both P_N and Q use the same q_ref.
Their entropy is thus accumulated only before that stop, where
P_N agrees with the actual UGL law by stopped uniqueness. Applying
the estimates in Section 2 proves OSF13 uniformly in N.

The source-supermartingale maximal inequality bounds the ORIGINAL
height-hit probability by B_(s+h)/N, including an entrance already
above N and a true jump overshoot. The displacement hit costs
C h^(1+sigma). Actual original-domain exits, including exits before
the block begins, are charged by e_dom(s+h). The exact reference
continuation after a temporary stop does not receive the original
source budget. Pinsker plus this coupling, followed by N to infinity,
therefore gives OSF14 with no final B/H term.

## 4. Zero-birth exponent and stated limit

Concavity of u^gamma gives the birth-block integral as the sum of a
b0^gamma contribution and

    a^gamma int_0^h u^[gamma+theta(1+1/sigma)] du.

After the prescribed classical zero-birth limit, its square root
has exponent rho_0=[1+gamma+theta(1+1/sigma)]/2.

At theta approaching theta_* from below,

    gamma_* = 2sigma/(2beta+sigma),
    gamma_*+theta_*(1+1/sigma)=1+theta_*,

so the supremum is exactly 1+theta_*/2. Optimizing kappa downward
toward sigma gives OSF18,
1+sigma(2-3sigma)/[2(2-sigma)].
This is strictly between 1 and 1+sigma/2 in the stated order range,
and below the rare unit-gap scale exponent 1+sigma.

Thus the new displayed error can be o(h) at fixed metric and
selector, but the certified additive bound still does not beat
h^(1+sigma). The note correctly labels that comparison as a
limitation of an upper certificate rather than a lower error bound.

## 5. Remaining scope

The actual q_U is unchanged until its honest original-domain exit.
The temporary height cutoff only justifies likelihood comparison and
is removed using the actual source. The reference has NDF spatial
smoothing; no velocity or full-phase density is inferred.

What is still missing is a relative accepted-channel comparison or
another native signed argument that retains actual receipt heights,
source/contact positions, and common physical time. No mathematical
revision is requested.
