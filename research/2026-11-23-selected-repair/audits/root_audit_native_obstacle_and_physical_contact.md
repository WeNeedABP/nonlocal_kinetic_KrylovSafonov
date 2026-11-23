# Root audit: bounded native obstacle and the below-one physical contact error

Date: 2026-11-23. Auditor: `/root`.

**Verdict: PASS in the exact stated scopes.** Read in full and independently
reconstructed NBO37,
`../notes/potential_bounded_negative_power_obstacle_and_price_contact.md`,
exact Git blob `4dbc1d752be9b8ad392dd9168024601c231a18cd`, and PCT37,
`../notes/potential_native_obstacle_physical_contact_transfer.md`,
exact blob `8ca275181bd386407e3e4a48bbf925e8f26f324c`. NPP37's exact
source and its independent audit are the declared inputs. No complete
material/current or regularity assertion follows from this audit.

## Exact obstacle and its actual weighted contact

For `w=B^(-epsilon)`, the identity
`v/w=(pi/2)^epsilon` is exact because `epsilon=1/(m-1)`.
Since `R<=1`, its negative-power Gaussian average B is at least one,
so `0<w<=1`. The native polynomial price bound therefore gives the
global obstacle `v<=a_p w`, including every zero-feature receiver.
The factor a_p can be chosen uniformly on the fixed positive bands,
and `a_p-1=O(p[1+log(1/p)])`.

Writing `x=pi/2`, the contact integrand is exactly
`C|w/v-1|=v|x^(1-epsilon)-x|`. On `x<=1`, its difference is at most
epsilon: its exact maximum is
`epsilon(1-epsilon)^((1-epsilon)/epsilon)`. On `x>=1`, the bound
`1-x^(-epsilon)<=epsilon log x` is integrated with the original C
weight, whose mass is at most M. These two estimates prove O7 and O8.
They do not assume that an unweighted logarithm of the price is integrable.

The negative-feature price moments follow from
`k-alpha-s>=k(1-p)` for `s<=alpha` and Jensen under the ACTUAL base
posterior. The cancellation with `R^(p-1)` is exact. Thus the moment
has constant `2M`, independent of p and source rarity. The Gaussian
semiconvexity of log B gives only the claimed upper Hessian of log w;
no lower curvature has been inferred.

## Physical generator estimate

On a ball with radius proportional to the sending u, the native fixed
Lipschitz bound makes u at least half that value. The global obstacle
then bounds log w below on that ball. Opposite secants and its upper
Hessian bound give the asserted gradient estimate. Consequently the
physical upper Hessian of `h=a_p w-v` is bounded by

    K(u)=C_stage u^(-2)(1+|log u|)^2.

Only the fixed velocity Hessian of v is needed; second spatial
derivatives of the original native field are not assumed.

For the nonnegative h, enlarge K to dominate a fixed multiple of the
inverse square of the local radius. Since h<=2, the test length
`sqrt(2h/K)` then lies inside the ball at each point of a smaller ball.
The quadratic UPPER support inequality and nonnegativity imply
`|grad h|^2<=2Kh`. This direction of the curvature argument is correct.
It implies a local Lipschitz bound for sqrt(h), even at zeros. Outside
that local ball, the true global nonnegativity bounds a downward jump
by the sending h; the enlargement of K makes the combined global bound
`min(h,C sqrt(Kh)|w_mark|)` valid there as well.

The full radial integral of this bound is
`C K^(sigma/2)h^(1-sigma/2)` precisely for `0<sigma<1`.
The small-mark integral uses `int_0^r t^(-sigma)dt`; its divergence
at sigma>=1 is real and is explicitly excluded. Large marks use h,
so no physical receiving tail has been removed.

Weighted Holder with exponents `1/(1-sigma/2)` and `2/sigma` leaves
the exact moment `int pi u^(-2)(1+|log u|)^2`. For alpha>2 choose
`2<s<alpha` and apply the proved negative-feature price moment.
This establishes the global PCT bound, including arbitrarily small
positive features, with rate `[p(1+log(1/p))]^(1-sigma/2)`.

## Limits preserved

The rate compares the NEGATIVE physical generator of `a_p w-v` under
the same actual bounded row. It is a lower comparison for `a_p L_q w`
against `L_q v`. It is neither the opposite sign nor a differentiated
small contact integral.

Constants depend on the fixed native classical stage and on the fixed
positive elapsed-time and observer-age bands. The newly justified
stage-before-p order is therefore essential. The initial elapsed-time
boundary layer, material derivative of w, covariance derivative,
source-row transport and complete selected current remain separate
obligations. The unrestricted target remains open.
