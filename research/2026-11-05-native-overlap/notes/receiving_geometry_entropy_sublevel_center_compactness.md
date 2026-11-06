# A Legendre entropy sublevel confines its inverse center at every source

Date: 2026-11-06. Author: `/root/receiving_pressure`.
Abbreviation: ESC.

Claim status: **WRITTEN AUXILIARY PROOF; independent audit requested.**
This is a pointwise localization lemma for the GSE/GCF free energy.
It is not a propagated height estimate or a spatial overlap theorem.

## 1. Setup and stronger pointwise statement

Fix a probability prior `chi`, supported in `B_S` with `S>0`, and
`||chi||_infinity<infinity`. Let `e>=0` be a measurable extended field
on that velocity support, fix `b,theta>0`, and take any finite center c
whose Gibbs normalization is positive:

    pi(v)=rho^(-1)chi(v)exp[-(e(v)+b|v-c|^2)/theta],
    u=E_pi v,       Sigma=Cov_pi(v),
    H=-theta log rho,       Phi=H-b|c-u|^2.                 (ESC1)

No differentiability in x, t, or v is needed for the lemma. The
variational identity of GSE, `receiving_geometry_legendre_seed_and_fan_debit.md`,
blob `06bdaf1ca54f9c327258cdac046fa8ce08570b3a`, gives

    Phi=E_pi e+b tr Sigma+theta KL(pi|chi)>=0.             (ESC2)

The identity also follows directly by integrating the logarithm of
(ESC1); all these terms are finite when rho is positive, because
`z exp(-z/theta)` is bounded on `z>=0` and the velocity support is
bounded. In particular, `Phi<=M` implies

    KL(pi|chi)<=M/theta.                                  (ESC3)

The assertion is that this SINGLE pointwise bound already implies
quantitative covariance nondegeneracy and a bound on `|c|`, with no
upper bound for Phi at neighboring means and no later L1 receiver
premise. The constants below depend only on `M,b,theta,S,||chi||_infinity`.

## 2. Entropy alone prevents covariance collapse on this sublevel

Since the prior is bounded,

    int pi log pi
       =KL(pi|chi)+int pi log chi
       <=M/theta+log||chi||_infinity.

Relative entropy to the Gaussian with the same mean and covariance
is nonnegative. Consequently

    det Sigma>=(2 pi e)^(-d)||chi||_infinity^(-2)
                                          exp(-2M/theta).

Because the velocity support lies in `B_S`, `Sigma<=S^2 I`. Hence

    Sigma>=kappa_M I,
    kappa_M=(2 pi e)^(-d)||chi||_infinity^(-2)
                   exp(-2M/theta) S^(-2(d-1))>0.           (ESC4)

The same estimate confines the mean away from the boundary of its
support ball. If `u!=0`, take `n=u/|u|`. Then
`kappa_M<=Var(n dot v)<=S^2-|u|^2`, so

    |u|<=sqrt(S^2-kappa_M)<=S-kappa_M/(2S).               (ESC4a)

The assertion is immediate when `u=0`. Thus a fixed low-Phi cutoff
also stays inside a fixed inner mean ball.

There is no circular assumption that the covariance was already
invertible. The Gibbs law is an absolutely continuous probability
measure; a zero variance in a nonzero direction would place it on
an affine hyperplane of zero Lebesgue measure. Thus the Gaussian
comparison is legitimate, or can first be made with a small added
isotropic covariance and then passed to the limit.

## 3. A mean-zero projection has mass against a large center tilt

If `c=u`, there is nothing to prove. Otherwise put

    n=(c-u)/|c-u|,       Y=n dot(v-u).

Then `E Y=0`, `|Y|<=2S`, and `E Y^2>=kappa_M`. Therefore

    E Y_-=E Y_+=E|Y|/2>=kappa_M/(4S).

Set `delta_M=kappa_M/(8S)`. The contribution of `0<=Y_-<delta_M`
to the preceding expectation is at most delta_M; the remaining
contribution is at most `2S P(Y<=-delta_M)`. It follows that

    P_pi(Y<=-delta_M)>=kappa_M/(16S^2)=:p_M>0.              (ESC5)

On this same set, the exact logarithmic Gibbs identity and `e>=0`
give

    theta log(pi/chi)
       =Phi-e-b|v-u|^2+2b(c-u) dot(v-u)
       <=M-2b|c-u|delta_M.

Integrating against the probability prior and using (ESC5) yields

    p_M<=exp[(M-2b|c-u|delta_M)/theta].

Thus the quantitative center bound is

    |c-u|<=4S [M+theta log(16S^2/kappa_M)]/(b kappa_M),
    |c|<=S+4S [M+theta log(16S^2/kappa_M)]/(b kappa_M)
                  =:C_M.                                  (ESC6)

All constants are independent of spatial or temporal derivatives of
the field. Since `kappa_M<=S^2` for any admissible probability law,
the displayed logarithm is positive.

The same calculation bounds the normalization from below:

    rho=exp[-(Phi+b|c-u|^2)/theta]
          >=exp[-(M+b(C_M+S)^2)/theta]>0.                  (ESC7)

The rough expression on the right is sufficient; no optimization
of this localization constant is claimed.

## 4. Consequences for the finite-center GCF route

For smooth finite-index data, GCF gives `D_c beta=(2b/theta)Sigma`.
On the sublevel `Phi(beta(c))<=M`, (ESC4) therefore supplies positive
upper and lower center Jacobian bounds, and (ESC6) confines that
entire sublevel to a fixed center ball. In particular, a cutoff in
Phi supported below M can be implemented without an uncontrolled
center face at infinity. Derivatives of that cutoff and actual level-
set fluxes still have to be retained.

For fixed `M/theta`, the covariance lower bound is uniform in the
height scale theta; the center bound naturally grows like `theta/b`
with the other displayed data fixed. Both are finite parameters that
can be fixed before a native limit.

This is stronger than merely retaining the initial GSE receiver seed:
covariance can collapse at later sources only by leaving every fixed
Legendre entropy sublevel. It does not prevent such a height exit.
GAV, `receiving_geometry_spacetime_center_face_variation.md`, blob
`ec964eaddd1b9f31482ee2831e8e99b9fe61468d`, also shows that these
pointwise bounds do not control the absolute variation of the true
center face; its signed cancellations remain necessary.

The statement is pointwise in the source. It does not replace the
conditional center law of an x-feedback process by a Gaussian law,
and it does not transfer an actual NET/NSE receiving budget to the
ballistic fans of GSE. The remaining obligation is a source-controlled
propagation of a sufficiently large low-Phi population, or a signed
upper payment for GSE19 that prevents its loss.
