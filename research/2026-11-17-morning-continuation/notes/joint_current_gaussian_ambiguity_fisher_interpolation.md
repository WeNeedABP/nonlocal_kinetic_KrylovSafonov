# Gaussian ambiguity Fisher interpolation with the retained heat energy

Date: 2026-11-17 UTC. Author: `/root/joint_current`.
Identifier: **AFI27**, version 1.
Status: proved auxiliary Gaussian identities and a scoped scalar-current
refinement; independent audit requested. No complete native clock is claimed.

The Brier ambiguity density is not Gaussian-log-semiconvex with the
same constant as each color. Its exact failure is nevertheless an
already present posterior heat energy. Keeping that term gives a sharper
score bound than estimating its two colored scores separately.

## 1. One common Gaussian observation

Let P_i be two finite nonzero colored measures convolved with the SAME
centered Gaussian of ACTUAL positive covariance Gamma. Write

    P=P_0+P_1, u=P_1/P, U=u(1-u),
    d=grad log(P_1/P_0),
    h_q=P U^q=P_0^q P_1^q P^(1-2q), H_q=int h_q,
                       1/2<=q<=1.                       (AFI1)

The original tag is unchanged. No coefficient or color is refitted
against another law. For any constant positive-semidefinite K, put

    G_(q,K)=int h_q |grad log h_q|_K^2,
    kappa_K=tr(K Gamma^(-1)).

At q=1, h_1=b=P U and H_1=B is the Brier ambiguity. At q=1/2,
h_(1/2)=sqrt(P_0P_1) is the HSC geometric density.

## 2. The exact Hessian correction

Let g_i=grad log P_i and H_i=Hess log P_i. Gaussian posterior
differentiation gives `H_i>=-Gamma^(-1)`. Also

    Hess log P=(1-u)H_0+u H_1+U d d^T.

Consequently

    Hess log h_q
       =[1-q+(2q-1)u] H_0
         +[q-(2q-1)u] H_1 -(2q-1)U d d^T

       >=-Gamma^(-1)-(2q-1)U d d^T.               (AFI2)

The two displayed Hessian coefficients are nonnegative and sum to
one throughout the specified q interval. Integrating by parts gives
the retained-energy bound

    G_(q,K)
       <=kappa_K H_q+(2q-1)int h_q U |d|_K^2.      (AFI3)

In particular,

    int b |grad log b|_K^2
       <=kappa_K B+int P |grad u|_K^2.             (AFI4)

The extra term is exact in its origin: `b U |d|^2=P|grad u|^2`.
It may not be dropped. This is a joint score/heat estimate, not a
standalone `C kappa B` score inequality.

These integrations are valid without latent phase moments. One can
first truncate the latent measures and use output cutoffs. Since
`h_q<=sqrt(P_0P_1)` for q>=1/2, Cauchy--Schwarz between the two
colored densities and conditional Gaussian-score Jensen bound
every displayed score-square integral uniformly on a positive
covariance floor. The cutoff terms then vanish. The same argument
is MHD9's mixed Gaussian moment bound.

## 3. Exact common heat and an explicit interpolation coefficient

For auxiliary unit heat in K, increase Gamma to Gamma+2tau K while
keeping the prior fixed. Direct differentiation of the concave
binary function U^q gives

    partial_K H_q
      =q int h_q [(1-q)+(4q-2)U] |d|_K^2 >=0.      (AFI5)

Indeed
`-(U^q)''=q U^(q-2)[(1-q)+(4q-2)U]` in posterior u.
As `0<U<=1/4`,

    (2q-1)U
       <=[(2q-1)/(2q)] q[(1-q)+(4q-2)U].

Thus the previous estimate can equivalently be kept as

    G_(q,K) <=kappa_K H_q
                     +[(2q-1)/(2q)] partial_K H_q. (AFI6)

At q=1/2 it is HSC's geometric score estimate with no extra heat.
At q=1, `partial_K B=2 int P|grad u|_K^2`, so AFI6 is precisely
AFI4. The coefficient of the heat approaches one half as q tends
to one; it does not tend to zero at the Brier endpoint.

The heat coefficient in AFI6 is sharp for this general argument.
In one dimension take two equally weighted latent atoms at +/-a,
observed with variance one. Each `Hess log P_i=-1`, so AFI2--3 are
equalities. Their posterior satisfies `u(y)->1/2` as a tends to
zero. The ratio between AFI3's correction and AFI5's heat therefore
tends to `(2q-1)/(2q)` for each fixed q>1/2. This also shows directly
that AFI4 cannot in general be strengthened to `G_b<=kappa B`.

## 4. Consequence for the actual scalar coefficient score

Use LAP's SAME-prior scalar local flux, with
`lambda<=A_i<=Lambda`, backward copy `0<=theta<lambda`,
`lambda_g=lambda-theta`, and `Delta=A_1-A_0`.
Its full Brier current is exactly

    J_B=-2 int b [D Delta+Delta D log b] Du
                              -2 int P(A-theta)(Du)^2,
    A=(1-u)A_0+u A_1.

LAP18 followed by AFI4 yields the concrete refinement

    J_B <=-[lambda_g-(Lambda-lambda)^2/(2lambda_g)]
                                      int P(Du)^2
          +(1/(2lambda_g))int b |D Delta|^2
          +[(Lambda-lambda)^2/(2lambda_g)] kappa B. (AFI7)

This retains BOTH the coefficient-gradient term and the possible
loss of the negative Fisher coefficient at large contrast. In
particular it is not an all-contrast absorption. It sharpens the
score ledger without asserting a new proper-class Holder theorem:
the repository already has stronger small-contrast results, and
the remaining coefficient-gradient/current integration still needs
its own argument.

All statements above concern the displayed local part of a current.
For a nonlocal Taylor reduction, its exact remainder, remaining
marks, and changing coefficient label are still present. AFI does
not replace them by a different observation or by separate bounds
whose signs were not retained.

## Provenance and remaining use

- LAP27 v1 `e5d8edfb9d7364ade56a6626e77ef4a94338a8ad` supplies the
  exact ambiguity-density heat PDE and scalar currents; AFI2--6
  refine its score payment by retaining the posterior heat term.
- HSC27 v1 `74dc261aae2f3241feed7219812d251b64e96b85` is the q=1/2
  geometric endpoint.
- MHD27 v1 `c2e0d07b80642e25a6ac6931f9572e9bb28002da` supplies the
  same-prior Gaussian mixed-moment justification and matrix context.

The useful next action is to test AFI3 in a jointly signed coefficient
potential calculation BEFORE applying Young separately. A genuine
improvement would have to pay its retained heat at every contrast
and keep the native covariance/time/source geometry. The present
interpolation itself does not do so.

Fixed project window: 2026-11-17 08:04:46--18:04:46 UTC.
