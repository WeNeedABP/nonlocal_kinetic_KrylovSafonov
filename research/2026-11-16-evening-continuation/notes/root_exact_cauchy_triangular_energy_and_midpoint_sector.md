# Exact Cauchy triangular energy and a calibrated midpoint sector

Date: 2026-11-17 UTC. Author: `/root`.
Identifier: **CTE26**, version 1.
Status: complete explicit kernel/sector calculation; separate audit requested.
The critical clock and literal native source remain unresolved.

This specializes the current common-information calculation to one
velocity dimension and order one. It computes the exact pointwise
triangular energy of a Cauchy density, including its best uniform
constant. Endpoint symmetrization then gives an explicit midpoint
sector bound whose contrast coefficient stays bounded at every fixed
positive ellipticity ratio. Only the KERNEL constant is claimed sharp;
the final sector constant is an upper bound, not an optimality claim.

## 1. Exact kernel identity with every mark

Use

    nu(dw)=dw/(pi w^2),
    L0 f=PV int [f(v+w)-f(v)] nu(dw),
    p_a(y)=a/[pi(a^2+y^2)],   a>0.

Thus the Fourier symbol of L0 is `-|xi|`, and p_a is its exact
semigroup density. Define the nonnegative triangular kernel energy

    I_a(y)=int [p_a(y+h)-p_a(y)]^2
                     /[2(p_a(y+h)+p_a(y))] dh/(pi h^2).       (CTE1)

The integral is absolutely convergent at zero and infinity. Put
`r=y/a`, `A=1+r^2`. Then the exact formula is

    I_a(y)/p_a(y)
       =1/(2a) [1-2/A+2/(A sqrt(A+1))].                       (CTE2)

In particular

    0<=I_a(y)<=p_a(y)/(2a),                                   (CTE3)

and `1/(2a)` is the BEST uniform coefficient, approached as
`|y|/a -> infinity`. At the origin the ratio is
`(sqrt(2)-1)/(2a)`.

Here is a full elementary proof. Scaling reduces to a=1. Substitute
`z=y+h` and `A=1+y^2`. Since

    [1/(1+z^2)-1/A]^2/[1/(1+z^2)+1/A]
          =(A-1-z^2)^2/[A(1+z^2)(A+1+z^2)],

the factor `(z-y)^2` cancels the Levy denominator and CTE1 becomes

    I_1(y)=1/(2pi^2 A)
              int (z+y)^2/[(z^2+1)(z^2+A+1)] dz.             (CTE4)

The odd cross term integrates to zero. The remaining partial fraction
identity is

    (z^2+A-1)/[(z^2+1)(z^2+A+1)]
      =[(A-2)/A]/(z^2+1)+[2/A]/(z^2+A+1).                   (CTE5)

Integrating each rational term over the real line and dividing by
`p_1(y)=1/(pi A)` proves CTE2. The bracket is at most one because
`sqrt(A+1)>1`, and tends to one as A tends to infinity. Its
nonnegativity also follows directly from CTE1. This proves CTE3 and
the sharpness assertion without a numerical approximation.

## 2. The same actual law and the true spatial focal observation

Let an existing actual one-dimensional kinetic law have `X'=V` and
original even row `lambda<=q(t,omega,w)<=Lambda` against nu. The
label `0<=F<=L` is measurable at its original birth; equivalently one
may explicitly assume the common-row martingale problem in the
filtration including F. No future conditioning is inserted.

Take an independent Cauchy velocity copy of rate theta>0 and its
genuine ballistic integral. At remaining time tau,

    W_tau=int_0^tau r dS_r,
    a=theta tau^2/2,
    K_y=p_a(y-X-tau V),
    m(y)=E K_y,       u(y)=E[F K_y]/m(y),
    G2=E F^2-int m u^2=E int K_y(F-u(y))^2 dy.                (CTE6)

Only `X+tau V+W_tau` is observed. The full natural ground factor is
NOT part of this theorem; q here is the ORIGINAL bounded even row.

Write `h=tau w`, `K'=K_(y+h)`, `u'=u(y+h)`, `d=u'-u`, and

    D2=int m(y) d^2 dy nu(dw),
    M(y,w)=[m(y)+m(y+h)]/2,
    kappa_y(w)=(K'-K_y)^2/[2(K'+K_y)],
    J=int E[kappa_y(w)(F-(u+u')/2)^2] dy nu(dw).             (CTE7)

All these are the same actual prior and independent copy. The
midpoint in J is an arithmetic midpoint of the two output predictors,
not a new fitted posterior or a new latent law.

The pointwise identity

    (F-(u+u')/2)^2
       =[(F-u)^2+(F-u')^2]/2-(u'-u)^2/4

and the involution `(y,w)->(y+tau w,-w)` give EXACTLY

    J=int E[kappa_y(w)(F-u(y))^2] dy nu(dw)
          -(1/4)int E[kappa_y(w)] d^2 dy nu(dw).             (CTE8)

This retains a further nonnegative subtraction. No Cauchy inequality
or prior exchange is needed in CTE8.

Change from physical w to h=tau w in CTE1. The physical Levy measure
acquires the factor tau, so CTE3 yields at every latent state and y

    int kappa_y(w) nu(dw)<=tau K_y/(2a)=K_y/(theta tau).

Consequently

    0<=J<=G2/(theta tau).                                   (CTE9)

This is one FULL-minus-observed information gap. It is not a sum of
markwise coefficient potentials and not an adjacent-copy-scale gap.

## 3. Exact midpoint sector and its explicit constants

Put

    a0=(lambda+Lambda)/2,    R=Lambda-lambda,
    rho=R/(2a0)=(Lambda-lambda)/(Lambda+lambda)<1.

The exact square current along the focal characteristic, including
reverse copy, is the ISC8 current. Pairing output endpoints in the
ISC10 identity gives

    C2=-(a0-theta)D2
        -int d E[(q_w-a0)(K'-K_y)(F-(u+u')/2)] dy nu(dw).
                                                                  (CTE10)

This uses original increment evenness only. In particular it is valid
for theta larger than lambda: the auxiliary difference of rows may be
signed, but the actual physical row and actual independent copy are
both unchanged positive laws. The inequality below requires only
`0<theta<a0`, so the midpoint square coefficient is positive.

Since `|q-a0|<=R/2`, conditional Cauchy gives

    |E[(q-a0)(K'-K)(F-(u+u')/2)]|
          <=R sqrt(M E[kappa(F-(u+u')/2)^2]).

Integrate and use `int M d^2=int m d^2` by the same endpoint
involution. Combining with CTE9 proves

    C2<=-(a0-theta)D2+R sqrt[D2 G2/(theta tau)].              (CTE11)

Completing this scalar square, without retaining dissipation, gives

    C2<=R^2 G2/[4theta(a0-theta)tau].                        (CTE12)

The best theta in THIS bound is `theta=a0/2`, yielding

    C2<=4rho^2 G2/tau.                                      (CTE13)

More generally, fix any desired retained fraction `0<=chi<1` of
the midpoint square and choose `theta=(1-chi)a0/2`. Then

    C2<=-chi a0 D2+[4rho^2/(1-chi)^2] G2/tau.                (CTE14)

Indeed the unspent negative coefficient after reserving `chi a0`
is exactly theta, so completing the remaining square gives
`R^2/(4theta^2)=4rho^2/(1-chi)^2`. This is a calculated upper
constant; it is not asserted to be the optimal physical sector norm.

## 4. Powers, source, and stopping terms

For `1<gamma<=2`, let

    Ggamma=E F^gamma-int m u^gamma,
    Dgamma=int m(y) D_gamma(u(y),u(y+tau w)) dy nu(dw),
    D_gamma(a,b)=a^gamma-b^gamma-gamma b^(gamma-1)(a-b).

Apply CTE14 to base `(F+s)mu` and immutable label `F/(F+s)`,
then integrate the positive Stieltjes identity ISC15--16. Its
constants do not depend on s or the finite base mass. This gives

    (partial_t-partial_tau)P_gamma
       <=-chi a0 Dgamma+[4rho^2/(1-chi)^2]Ggamma/tau.          (CTE15)

The directed Bregman orientation and source/refit remain those in
ISC. At a fixed terminal horizon the left side is the derivative
of Ggamma with respect to remaining time, before sources are added.
On positive copy floors the actual weak chain and full-mark limit
are exactly those verified in ISC; the elementary kernel identity
does not change their hypotheses.

An actual renewal source of rate h^(-1) adds exactly

    h^(-1)[Ggamma(current)-Ggamma(incoming)
                    -int b D_gamma(v_incoming,u_current)].  (CTE16)

This term is not assigned a favorable sign. If a genuine postjump
receiving sink is present, its reverse contribution is the integral
of `D_gamma(F_received,u_current(O_received))` on that SAME exit
measure and copy. It is nonnegative and bounded for bounded F, so
JKS's total exit-mass bound pays it, without estimating a birth hazard.
No globally surviving parent is substituted for the ordinary source.

## 5. What the exact constant does not settle

CTE removes a contrast-denominator blowup from this original-row
calculation and provides one exactly calibrated kernel case. Its
error still has the critical form `c G/tau`, with c positive whenever
the contrast is nonzero. Merely bounding c, or making c less than one,
does not give the reciprocal-divergent amplification in JSG/GAC:
in logarithmic scale z, `exp(-c z)` has finite integral for every c>0.
The model risk `r(tau)=r(tau0)(tau/tau0)^c` has a positive coarse face
and a finite logarithmic fine integral, illustrating this limitation.
Further use of the retained dissipation or native chronology would
require an additional argument. The literal source is also unchanged.

In particular the estimate is not an unrestricted Holder theorem,
an actual spatial Lp theorem, or a proof that the full information
gap can be replaced by an adjacent-copy gap. AIG's actual initial-
snapshot test addresses that last proposed substitution separately.

## 6. Provenance and check

- ISC26 v2,
  `fourier_increment_weighted_common_information_sector_and_reverse_age_source.md`,
  **ab9184e622f2b62cfdedd174beec4cf1219866db**: exact centered current,
  positive all-power mixture, actual label premise and literal source.
- TBC, **f23d3bc7796fb18dc49b423d1a43ad40fd456cfc**, already provides
  the generic binary critical-clock regime. It is not claimed anew.
- JKS26, **4b2627d457b89d21a0e9c49580a8a56ea305fada**: true postbirth
  killing and positive receiving-exit accounting.

The Fourier worker proposed the endpoint triangular-energy sector;
the root supplied and reconstructed the exact Cauchy integral, the
endpoint identity CTE8, and the explicit optimized constants above.
The companion worker's general-kernel proof is not a premise here.
An exact symbolic partial-fraction check and high-precision quadrature
are in `../experiments/cauchy_triangular_energy_check.py` and
`../outputs/cauchy_triangular_energy_check.json`. They corroborate the
analytic proof; they are not its justification or an all-kernel test.
