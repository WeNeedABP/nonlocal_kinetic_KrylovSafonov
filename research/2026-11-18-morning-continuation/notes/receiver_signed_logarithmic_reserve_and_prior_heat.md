# Signed logarithmic comparison and the bounded-prior heat current

18 November 2026. SLC29 v1. These are two consequences of the conservative one-sided mixture in OSR29, with the exact source and the gain at a partially filled floor retained. They interpolate the genuine Brier prior, not the physical bit.

Let x be the full conservative dominant density of mass one and y the original rare subdensity on a positive time-to-go floor, as in OSR29. Put Y=y+epsilon x, t=y/Y, and write c for the coefficient of the one-sided rough Brier loss before the Mellin integration, including the number of moving axes. Thus for every log prior a, with u=e^a Y/(x+e^a Y), the Brier functional B_a=int x u has frozen physical derivative at least
$$
 -{c\over h}\int x u^2(1-u)t^2\,ds
 -\int e^a(1-u)^2\,d\xi.
$$
Here xi is the same actual positive-time rare receiver (including the declared trace at the actual phase); there is no dominant killing. The complete physical compensators and the matched future observer of PBS29/TKH29 or LTH29 underlie this inequality. Fixed positive floors and cutoffs are understood.

## A signed prior heat

Subtract the frozen scalar baseline B_a^0=int x v, v=e^a epsilon/(1+e^a epsilon), and write j_a=x(u-v), J_a=int j_a. At frozen epsilon, B_a^0 is constant in the moving physical time. Put
$$
 V_0=v(1-v),\quad V=(1-t)u(1-u),\qquad
 b_a=-\epsilon\partial_\epsilon j_a=x(V_0-V)\ge0 .
$$
Indeed the last difference is epsilon e^a times the difference of (1+epsilon e^a)^(-2) and (1+(Y/x)e^a)^(-2). Since u>=v,
$$
 vV_0-u(1+t)V\le v(V_0-V)\le V_0-V .
$$
Writing the left side as v^2(1-v)-(1-t^2)u^2(1-u), this proves
$$
 x u^2(1-u)t^2\le
 x[u^2(1-u)-v^2(1-v)]+b_a .
$$
The prior identity (partial_a-partial_aa)(xu)=2xu^2(1-u) applies also to xv. If epsilon=epsilon_0(h/H)^M and M>=c, the explicit floor derivative absorbs c b_a/h. Thus, in the physical-time and immutable-prior variables,
$$
 d_sJ_a\ge {c\over 2h}(\partial_{aa}-\partial_a)J_a\,ds
                 -\int e^a(1-u)^2\,d\xi .                            \tag{1}
$$
This signed heat comparison retains the bounded slope <=e^a at every fixed log prior and the localized likelihood factor at its actual terminal output. Testing (1) against a backwards Gaussian heat kernel is legitimate when the data and derivative pairings are integrable, first with finite cutoffs and then by their actual bounds. It does not remove the true physical source. Prior widths, drifts and integration over true emission time must still be matched for such a test.

## The exact logarithmic reserve

Define H=int x log(1+y/(epsilon x)). The exact integral int_R j_a da is its integrand, since integrating the difference of the two logistic profiles gives log(Y/(epsilon x)). Also
$$
 \int_{\mathbb R} xu^2(1-u)t^2\,da=xt^2/2,\qquad
 \int_{\mathbb R} b_a\,da=xt,\qquad
 \int_{\mathbb R} e^a(1-u)^2\,da=x/Y .
$$
For instance du/da=u(1-u) evaluates the first identity. Integration over prior with these true nonnegative densities, or the theta-down-to-zero limit of OSR's signed current before discarding its reserve, yields for every M>=0
$$
 d_s H\ge {1\over h}\int x(Mt-c t^2/2)\,ds
                  -\int {x\over y+\epsilon x}\,d\xi .                \tag{2}
$$
One direct justification uses the integrated frozen Brier inequality at each a and the exact floor derivative +M b_a/h, then Tonelli on the three displayed nonnegative terms; bounded H and the true sink bound <=epsilon^(-1)|xi| hold on the fixed positive physical floor. There is no baseline derivative in the frozen x mass. In particular M=c/2 retains the nonnegative term c/(2h)int x t(1-t). A phase-independent additional removal with observed subdensity at most K y ds/h costs at most K/h int x t, and is paid in (2) by increasing M to c/2+K. An arbitrary true removal does not satisfy this dominance merely from its small probability.

## Exact endpoint prices

If a decoder set G is assigned to the rare color, write e_0=int_G x, e_1=int_(G^c)y. Jensen separately under x restricted to the two decisions gives
$$
 H\le e_0\log(1+1/(\epsilon e_0))
      +(1-e_0)\log(1+e_1/[\epsilon(1-e_0)]),                         \tag{3}
$$
since |y|<=1. Zero-mass conventions follow by limits. The first term in (3) increases with e_0 and is bounded by E_0 log(1+1/(epsilon E_0)) for any known upper bound E_0; the second is at most log(1+E_1/epsilon) if e_1<=E_1. This distinguishes the small dominant mistake mass multiplied by a logarithm from the genuinely rare-side leakage inside a logarithm. LTH29 gives a coarse H lower log(1+exp(-Ck)/epsilon_0) on its mixed face with this same dominant full law. Along one characteristic the exact remaining obligation is to compare the weighted source in (2), possibly using its positive reserve, with these two honest faces. Integrability at a fixed floor is insufficient for that comparison.

Sources: OSR29 v1 825c5b088b9cbf7f1a816b08df24c8c3407499ee and matching review ccd3e67dce977f51641908c3849b1ca6479c24c2; PBS29 v1 208b71a3c871059dfeadddb36c26dec525af736c; LTH29 v1 6679b3c62d035ba8a828de4850313dcc88c04ddd and matching review 7900ef4f9b36e509e1f1415c4c955c8bde816f6c. The positive reserve and the signed bounded-prior heat statement refer to this particular one-sided physical mixture.
