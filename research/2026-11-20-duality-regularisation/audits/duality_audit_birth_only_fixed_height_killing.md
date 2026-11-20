# Independent audit of birth-only fixed-height killing

Date: 20 November 2026. Auditor: /root/duality_bridge.
Candidate: challenge_birth_only_fixed_height_killing.md,
exact Git blob 12a99e9e49592da80ef95efef7a9c12ddb7b2327.
The prior c5d23242e18393b6e62fc5cea0ace44c053789eb version was
also read completely; the present version adds B6's temperature
normalization. Verdict: NO_GAP_FOUND in the declared finite-stage,
ordered native-limit and one-source-constraint scope.

## 1. Exact source and stopped chain

The constraint is GBC's untested BOTH-feature linear height
source. It is independent of the entropy observer. The actual
row and the height-killed populations must be rebuilt under
this constraint, as stated; neither the old mean-height law
nor a pointwise supersolution for the selected row is imported.

For G=(1+theta rho_M)^-p, G'<=0 and G is convex. The full
chain remainder includes the positive contribution from the
concavity of rho_M. Thus

    E S_stop >= E S_initial -C p theta A T
                         +B_tot-d_B+finite-stage error.

Rearranging gives
E(1-S_stop)+B_tot <= C p theta A T+d_B+error
when E S_initial>=1-error. Since S_stop<=1+C_theta alpha^p
at the TRUE receiver, adding the bounded negative part proves
B7. Deficit and birth are retained in one budget. No positive
source has been spent twice.

The full receiving cap is rho_M, not a hard cutoff at M0.
In particular the source secant in D_G(y,x) remains linear
in the actual overshoot y even when rho_M(y) is nearly M.

## 2. Reconstructed crossing dichotomy

At an own-height exit, x=H_I(pre)<=M0 and y=H_I(post)>=M0.
If y<=L_alpha/2, the opposite height is at least L_alpha/2,
so the terminal deficit is at least

    1-G(M0)-G(L_alpha/2).

For small alpha this is d0/2, with d0=1-G(M0).
This includes continuous first crossings.

If y>L_alpha/2, the first crossing is a jump because
M0<L_alpha/2. On x<=M0 and M>=M0,

    rho_M'(x)>=1/4,
    -G'(x)>=p theta/[4(1+theta M0)^2].

Therefore
D_G(y,x)=G(y)-G(x)-G'(x)(y-x)
is at least -1+c p(L_alpha/2-M0), and eventually at least one
when p/alpha is large. This directly pays d0/2 as well.

The crossing contribution is one nonnegative actual birth
among those counted by stopped jump compensation. Its
expectation is at most B_tot. This proves B12--13 without
assuming a post-killing transition or conditioning away a
large overshoot. Pure box exits are accounted for separately.

## 3. Limit order and temperature

For fixed M0,theta and M=alpha^-K, K>1,

    [1-G(M0)]/p -> log(1+theta M0).

The example p=c log log(1/alpha)/log(1/alpha), c>1, has
alpha^p=o(p), p/alpha->infinity, and p^2 log M->0.
All needed finite-stage errors are first made small at
fixed alpha,p,M0 and the other declared parameters.

The choice theta=1/M0 is valid because both quantities are
fixed before the native limit. It makes the denominator
asymptotic to p log 2 and the source numerator O(p A T/M0).
Thus B15's O(A T/M0) sink cost is correct. An allowance
D p still costs O(D), as B6 explicitly states. It cannot
be treated as O(D/M0).

The initial observer-strip face is selected before M0.
The proof therefore compares the sink with that fixed
positive face, not with an exponentially small opposite-core
overlap. The later choice of h0 uses the deterministic
fixed-core fine estimate. This order is noncircular.

## 4. Resources and limits of the result

The live feature-to-label error is O(p theta M0+alpha^p).
The total original birth is O(p theta A T)+d_B+O(alpha^p).
These are exactly the resources used by CAS on a fixed age
band. The constraint alone supplies no sign for an
observer-tested source and no automatic feasibility of the
unconstrained Young selector.

B5 correctly does not import the stronger normalized
occupation-height estimate of the old mean-height law.
The subsequent weighted-birth variant, if used, requires its
own proof. The remaining one-multiplier current comparison
is not resolved by this audit.

Dependencies fully reconstructed previously in this run:
GBC b349493d309a996f9d8be89564b88637489ceec6 and own audit
852ee381b96e781f94565d4534aaff6d4781abf3; FHK 7b81965c and
own audit a1eb55f2016535dd18cffdc149b28dcdc77ee1bc; CAS
7fc8fd2c and own audit 51b1f6fac9e9479fb041890a1f892f8040aa9ac6;
the literal ZBU32 fields 13364903477669cc33c67f721b252a011b191c57.

