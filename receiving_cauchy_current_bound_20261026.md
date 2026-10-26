# Integrating the receiving primitive before estimating its source current

Date: 2026-10-26. Author: `/root/quantitative_coupling`.
The bounded-receiver integration was proposed by `/root`; the stronger
cross-current estimate below keeps that integration inside the source
carre-du-champ before applying Cauchy--Schwarz.
Status: complete auxiliary calculation, self-checked; separate review pending.

Complete input read: SWO `solution_weighted_random_occupation_20261026.md`,
frozen `93d9107e61096a0cdc5d6ee006b8b2463d3dcb94`, and its RTO/VS inputs.
The SWO4 interior receiving collision flux is retained throughout.

## RCC1. Cutoff Cauchy kernel translation norms

Fix an even smooth cutoff chi, zero on [-1,1] and one outside [-2,2],
with values in [0,1]. For 0<epsilon<=1 set

    H_epsilon(z)=chi(z/epsilon)/z=epsilon^(-1)H_1(z/epsilon).

The value at zero is zero. Its first and second derivatives are
integrable, and scaling gives

    ||H_epsilon'||_1<=C epsilon^(-1),
    ||H_epsilon''||_1<=C epsilon^(-2).                    (RCC1.1)

Although H_epsilon itself is not globally L1, its translation difference
is, and

    ||H_epsilon(.+w)-H_epsilon||_1
                                <=C log(1+|w|/epsilon).  (RCC1.2)

For |w|<=epsilon, the first derivative bound proves this, since
`r<=2 log(1+r)` for 0<=r<=1. For |w|>epsilon, split the z integral into
`|z|<=2|w|` and its complement. On the first part the two truncated
1/z integrals cost at most `C[1+log(|w|/epsilon)]`. On the complement
the mean-value theorem and `|H_epsilon'(z)|<=C|z|^(-2)` give an O(1)
bound. Both are bounded by a constant times `log(1+|w|/epsilon)`.
Reflection handles negative w.

For the symmetric second difference, RCC1.1 and twice RCC1.2 give

    ||H_epsilon(.+w)+H_epsilon(.-w)-2H_epsilon||_1
       <=C min{(|w|/epsilon)^2,log(1+|w|/epsilon)}.        (RCC1.3)

The right side has quadratic behavior at zero and logarithmic growth
at infinity. In particular, for every 0<sigma<2,

    integral_R log^2(1+|w|/epsilon)|w|^(-1-sigma)dw
                                               =C_sigma epsilon^(-sigma),
    integral_R min{(|w|/epsilon)^2,log(1+|w|/epsilon)}
                             |w|^(-1-sigma)dw <=C_sigma epsilon^(-sigma).
                                                               (RCC1.4)

No derivative of a receiving function or of the kernel coefficient is
used in these estimates.

## RCC2. The receiving-integrated source-velocity test

At fixed physical time S and position X, let

    F(u)=H_U(u) integral_0^Delta g(S,X+z,u)dz,

where 0<=g<=1 and H_U is a fixed bounded density supported on a compact
receiving interval. Negative Delta is interpreted by orientation. Then
`||F||infinity<=C|Delta|`, and define for every source velocity V

    B_epsilon(V)=integral_R F(u)H_epsilon(V-u)du.

The bounded receiving support gives, uniformly in V,

    |B_epsilon(V)|<=C |Delta| log(e/epsilon).             (RCC2.1)

For an actual source kernel K(V,w) with stable upper constant Lambda,
RCC1.2 gives

    |B_epsilon(V+w)-B_epsilon(V)|
                    <=C |Delta| log(1+|w|/epsilon).

Consequently

    Gamma_K(B_epsilon)(V)<=C |Delta|^2 epsilon^(-sigma). (RCC2.2)

If K is also increment-even, RCC1.3 gives

    |L_K B_epsilon(V)|<=C |Delta| epsilon^(-sigma).       (RCC2.3)

The actual source kernel is held fixed at V while integrating u. It
does not depend on the dummy receiving velocity in these calculations.
The L1 translation estimates permit F to be merely bounded and measurable;
no receiving smoothness or density of the source law is required.

## RCC3. The source-color cross current

Let f be the actual source solution from SWO1, with
`E_f=E integral_0^tau Gamma_K(f)(S_r,X_r,V_r)dr`. The exact bilinear
identity is

    integral H_U(u) [integral_0^Delta g(S,X+z,u)dz]
                 Gamma_K(f,H_epsilon(.-u))(V)du
                              =Gamma_K(f,B_epsilon)(V). (RCC3.1)

At a source velocity jump, S and X do not change, so F(u) is the SAME
factor before and after the jump. This is why RCC3.1 is legitimate even
though F depends on the current source position and time. Absolute
integrability for the exchange follows, for fixed epsilon, from the
bounded receiving interval, the source Gamma bound and the smooth
bounded H_epsilon tests; one may first localize and then use the bounds
above.

Cauchy--Schwarz in the original jump measure, followed by RCC2.2, gives

    |Gamma_K(f,B_epsilon)(V)|
                   <=C |Delta| epsilon^(-sigma/2) Gamma_K(f)(V)^(1/2).

Thus the integrated cross current is bounded by

    C |Delta| epsilon^(-sigma/2) sqrt(T E_f).             (RCC3.2)

Taking absolute values separately for each receiving u would instead
give the weaker epsilon^(-(1+sigma)/2) factor. RCC3.2 retains the exact
signed receiving integration before applying the energy inequality.
It uses no favorable sign of the cross current itself.

## RCC4. Improved same-clock SWO remainder, with the flux retained

Keep SWO4's definitions of J_Delta^C and F_Delta,epsilon^C, with the
source color C=f(S,X,V), or C=1. The receiving cutoff omission satisfies

    integral H_U(u)1_(|V-u|<=2epsilon)du<=C epsilon

pointwise in the actual source velocity. It therefore costs C T epsilon;
no velocity-slab exponent is needed for this receiving-averaged term.

The endpoint primitive and original source terms cost
`C |Delta| log(e/epsilon)` times the appropriate bounded-source norms.
The source-generator term is exactly L_K B_epsilon and is bounded by
RCC2.3. The source-color cross term is RCC3.2. Hence the exact SWO product
identity proves

    |J_Delta^C+F_Delta,epsilon^C|
      <=C[epsilon+|Delta|epsilon^(-sigma)
          +|Delta|log(e/epsilon)
                         (1+T||h_f||infinity+T||h_g||infinity)
          +|Delta|epsilon^(-sigma/2)sqrt(T E_f)].          (RCC4.1)

For C=1 omit h_f and E_f. Constants include the fixed receiving density,
its support, kernel bounds and the finite horizon. All actual exit
records and receiving-tube admissibility conditions are those of SWO.

For bounded source and energy budgets, choosing
`epsilon=|Delta|^(1/(1+sigma))` gives

    |J_Delta^C+F_Delta,epsilon^C|
                              <=C |Delta|^(1/(1+sigma)). (RCC4.2)

Indeed the cross term has the strictly larger power
`(2+sigma)/(2(1+sigma))`, and the logarithmic endpoint/source terms are
also smaller. This is a bound on action PLUS the retained flux, at the
displayed epsilon depending on Delta. It is not a bound on J alone.

The full receiving operator in F is evaluated at (S,X+z,u), whereas
L_K B and Gamma_K(f,B) use the actual source base (S,X,V). They cannot
be interchanged for a merely measurable nondivergence kernel. Controlling
that interior receiving collision flux remains the missing same-clock
comparison, and the target remains unresolved.
