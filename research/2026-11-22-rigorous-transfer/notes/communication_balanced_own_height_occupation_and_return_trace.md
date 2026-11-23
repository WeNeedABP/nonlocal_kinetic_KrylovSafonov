# Whole-clock own-height occupation and the exact balanced return trace

Date: 22 November 2026. Author: `/root/original_communication`.
Identifier: **HOC35**.
Status: **proved finite-law corollary; independent audit requested**.

IPB's positive original-height drift pays more than its terminal height.
It gives a uniform unscaled own-height integral on the complete physical
and residual occupations. The residual part follows from an exact height
balance at the Poisson returns, including the actual terminal receiver.
No height-guard bound proportional to 1/alpha is needed in this conclusion.

## 1. Exact input

Use IPB35,
`communication_independent_poisson_balanced_full_native_law.md`, exact
**8de427d5326bea10958946dce12d203798c73ef0**, independently audited at
**29520e2030ec3b64091fafabbf7681af60e7ffd1**. Keep its complete original
nonnegative F, genuine source domain, actual full receiving exits,
physical calendar horizon T, and independent exponential half-cycles
of mean h. The initial mode is physical. Write n,a for actual physical
and residual phase occupations. Let L_I be the constant residual row
held during the relevant auxiliary piece.

The positive actual height-action budget in IPB I18 is

    A_+ := E int_0^U (A_mode F)_+ du <= C_+(H0+T+epsilon_h), (H1)
    H0=E F(initial).

The structural constant C_+ is independent of the live height/box guards,
classical derivatives, row-library size and final mesh. Every optional
height argument below uses that original complete F and this same law.

## 2. Calendar stopping pays the physical own-height integral

For every bounded operational stopping time theta before the terminal
stop, optional Dynkin and F>=0 give

    E F(theta) <= H0+A_+.                              (H2)

The same inequality holds at the actual terminal receiver and at stops
which freeze there. One may first use bounded phase/height and jump
localizations and then pass using IPB's integrable positive action and
the nonnegative true reward. This is the ordinary nonnegative
supermartingale estimate after subtracting the positive generator part;
it is not a claim of a pathwise upper bound on F.

For deterministic calendar r in [0,T], stop at its first attainment or
at the earlier true termination, and retain the terminal F if already
terminated. Residual intervals pause the calendar; a fixed r is almost
surely not a Poisson observation time. Hence the live contribution at
calendar r is its physical source value. Nonnegativity and H2 give

    int F dn <= T(H0+A_+).                             (H3)

There is no independence assumption between F and the random operational
clock. The argument uses deterministic calendar stops and then Tonelli.

## 3. Exact auxiliary height balance

Physical Campbell gives

    h E sum_(actual auxiliary starts) F(start)=int F dn.

Residual Campbell gives

    h E sum_(successful auxiliary returns) F(return)=int F da.

At each residual start, apply Dynkin to F up to its successful
exponential return or its true terminal exit. Sum over actual starts.
The noninitial successful returns and all starts are literal current
states; no height is moved to a different receiver. There is at most one
true auxiliary exit. Consequently

    int F da-int F dn
       =h int L_I F da
                    -h E[1_(auxiliary terminal exit) F(terminal)]. (H4)

This equality can be established first at finite height/box guards.
The start sum is integrable by H3 and physical Campbell; the positive
generator sum is integrable by H1. Nonnegative terminal rewards then
justify passage through the usual localizations. In IPB's fixed finite
experiment the full source generators themselves are integrable by its
retained P+N+|YF| bound, so the equality is finite on both sides.

Dropping only the favorable terminal-height term and retaining the
positive part of the actual residual generator yields

    int F da <= int F dn+h A_+,
    int F d(n+a) <=2T(H0+A_+)+h A_+.                  (H5)

The first line is stronger than replacing F by the live cap H in an
auxiliary-clock bound. Its right side does not grow with that cap.
H4 is also compatible with BVO's base-clock equality: choosing the
constant function one makes its generator term zero and recovers
a_bar=n_bar-h kappa after testing by a base observable. For F itself,
the original generator and the full terminal height cannot be omitted.

## 4. Consequences for the native feature and return samples

For the exact native feature G=exp(-alpha F/2),

    0<=1-G<=alpha F/2,       |1-G|^2<=1-G.

Therefore H3--H5 give the literal whole-clock own-tag estimate

    int (1-G) d(n+a)+int |1-G|^2 d(n+a)
       <=alpha [2T(H0+A_+)+h A_+].                  (H6)

This is an O(alpha) occupation estimate when T and the original source
budget are fixed, even if the honest height cap has been taken of order
1/alpha to make true height exits rare. It does not follow by replacing
the current height by that cap.

The same exact Campbell identities pay the return traces:

    h E sum_(noninitial physical births) F(birth)=int F da,
    h E sum_(auxiliary starts) F(start)=int F dn.       (H7)

The first physical birth contributes the separately known h H0 if it is
included. These are expectations over the actual, unconditioned born
cohorts, not expectations conditioned on successful calendar completion.

## 5. What is not asserted

The estimates supply no second or exponential moment of the unscaled
height, no mesh uniform in the native family, and no full-space density
bound. The source-free UBM35 countertest for a prescribed mesh remains
consistent: H1 is a consequence of IPB's stage-first mesh construction,
not an assumption justified by a one-height bound at arbitrary h.
Nor does H5 place the physical and residual full phase measures on the
same velocity law; their exact comparison remains BVO's resolvent
identity with its terminal error. Spatial communication is still open.
