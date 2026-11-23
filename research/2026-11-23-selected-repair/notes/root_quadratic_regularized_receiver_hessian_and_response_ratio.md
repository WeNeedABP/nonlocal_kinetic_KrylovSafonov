# The regularized receiver Hessian exposes the source-response ratio

Date: 2026-11-23 UTC. Author: `/root`.
Identifier: QRH37.
Status: exact local algebra and constant-row identities. It is not a full stable receiving estimate.

## Scope

Use QSE37 `ffc8eb9089f566b50757e9585d72eb0c371b3139` and QER37 `ea9beca66786d691b30a2857554ed377b1b197bb`. Fix one actual Gaussian prior and optimized source s, with m=2/p, B=K(R^(p-1)), C=s^m B and chi=B s^(m-2). The new native source satisfies `chi=k(v/s-1)` wherever s>0. Let K_0>0 be an allocated receiver penalty, distinct from the Gaussian kernel and the source penalty k.

For a physical source displacement h consider the exact regularized receiving relaxation

    R_(K_0)(h)=min_(x>=0){(1-p)(J_h-J)+p B_h x^m-pC
                    -2s^(m-1)B(x-s)+K_0(x-s)^2}.

At h=0 the unique minimizer is x=s. All derivatives below are local derivatives in one fixed physical direction D. Positive regularization justifies the same limiting identities at a vanishing weighted source.

## Exact Hessian

The envelope Hessian at h=0 is

    D^2 R_(K_0)=(1-p)D^2J+p s^m D^2B
         -[2chi/(K_0+(m-1)chi)] C(D log B)^2.

Indeed the receiver Hessian is `2[K_0+(m-1)chi]`, and the mixed derivative is `2s^(m-1)DB`. In logarithmic form this is

    (1-p)D^2J+p C D^2 log B
            +p C[(K_0-chi)/(K_0+(m-1)chi)](D log B)^2.

The adverse coefficient of the last square is at most `p/(m-1)` in magnitude. Thus QER pays its negative integral by a natural-scale relative entropy term. The Gaussian semiconvexity `D^2 log B>=-kappa_D^2` still leaves the absolute debit `-p kappa_D^2 C`; it cannot be discarded or declared relative merely because the conditional mean score is controlled. The full raw-loss rewriting instead gives a generic `-kappa_D^2 g_0` contribution and its adaptation debit, with no automatic extra p.

## Constant-row identity and the obstruction to a naive k upgrade

After integrating against the SAME prior, Gaussian differentiation and the identity A=PR give exactly

    int[(1-p)D^2J+p s^m D^2B]dmu
                  =p(1-p)int P R^p(D log R)^2=:V_D.

The D^2R terms cancel. Also `D log B=(p-1)E_rho[D log R]`; conditional Jensen and the actual Euler output marginal give

    int C(D log B)^2dmu<=(1-p)V_D/p.

For K_0=0 this recovers the familiar local free-source reserve `p V_D/(2-p)`. For a positive penalty the improvement depends on K_0/chi, not on K_0 alone. If an additional actual bound chi<=L is available, the adaptation coefficient can be bounded using `m-1+K_0/L`, giving the corresponding improved local fraction. There is no such uniform L from QSE stationarity: `chi=k(v/s-1)` can be large at a small optimized source.

Consequently the local near-contact metric in QPW does not prove its uniform full-current premise. A valid growing-penalty bridge must control high-response sources or pay them with a separately declared native/receiver resource. This is a precise missing obligation, not a counterexample to the native law or to the unrestricted PDE target. Every full stable argument must also integrate genuine finite shifts and retain the rough row, tails, literal covariance copy and actual source constraints.
