# A power-Young row selector at one age and on a fixed positive age band

Date: 20 November 2026. Author: `/root/duality_bridge`.
Identifier: **PYR34**.
Status: exact instantaneous common-carrier optimization estimate. It provides a source-subtracted common-action reserve with a small power-dependent error. It does not construct the complete native source-compatible law or prove the target theorem.

Inputs read completely: QFC34 **3cd104fadbbe9df03e9075dbdc5bfafec5161b74**, PH34 **d5609347bbddf7baef85ad219a5af987d42c9116**, the triangular-kernel derivative statement TDP34 **301a78ee51cf9631920dd14fe1927989dab99e2d**, and FUC34 **c50776d3fe1dff006b6444cd5a4b4e6f7cd96149**. The finite-band version below was checked after reading FHK34 **7b81965cc5ec5ba73192298b41fda9f6c459033a**; it does not import the FHK source constraint onto the selector constructed here.

## 1. Actual fields, common carrier, and tested source

Let mu be a finite positive measure, let 0<p<1, and let

    u_i(z)=1+theta rho(H_i(z)),  g_i=u_i^(-p),  1<=u_i<=U,

where rho is increasing and concave, 0<=rho'<=1. At a fixed observation age h>0 use the common triangular stable probability kernel K_h. Set

    n_i=K_h*(g_i mu),  s_0=n_1/(n_0+n_1),
    s_1=n_0/(n_0+n_1),  T_i=s_i^2,
    phi_i=K_h^*T_i,  E_h=int n_0 n_1/(n_0+n_1).

The two height populations use the SAME mu. In particular

    s_i>=beta:=1/(1+U^p),
    A(z):=sum_i g_i(z)phi_i(z),  int A dmu=E_h.       (Y1)

Let k(z,w) be the original increment-even coefficient, lambda<=k<=Lambda, and let nu(dw)=|w|^(-d-sigma)dw. For the two receiving signs put

    e(z,w)=1/2 sum_i [g_i(z+w)phi_i(z+w)
                     +g_i(z-w)phi_i(z-w)-2g_i(z)phi_i(z)],
    b_H(z,w)=1/2 sum_i G_i'(H_i(z))phi_i(z)
                        [H_i(z+w)+H_i(z-w)-2H_i(z)],
    G_i(H)=(1+theta rho(H))^(-p).                    (Y2)

The exact expression to be bounded is

    q(z,w)e(z,w)-k(z,w)b_H(z,w).                    (Y3)

The selected coefficient q acts on the genuine receiving feature, while the signed height source is the ORIGINAL k-source. No height field, receiving point, or source test has been frozen at a different location. Since e>=-A, increasing q by Delta q>=0 decreases Y3 by at most Delta q A.

All formulas can first be integrated on finite mark bands at finite classical height stages. The estimates below control the full small-mark remainder; the original compensated height source and its exterior debt must still be retained in an application.

## 2. Pointwise scalar minimization

Let eta=1/(p+1), and define

    S(z,w)=1/2 sum_(sign=+,-) sum_i g_i(z)
       int K_h(y-z) T_i(y)^(1-eta)T_i(y+sign w)^eta dy.

All increments here are velocity increments in the common phase chart. For every q>=0,

    q e-k b_H >=(p+1)q^eta k^(1-eta) S-(q+pk)A.    (Y4)

To see the source sign, concavity of rho gives

    u_i(z+w)-u_i(z)<=theta rho'(H_i(z))
                                     [H_i(z+w)-H_i(z)].

Multiplication by the negative derivative F_p'(u_i) reverses this inequality. Thus replacing the H-source by F_p'(u_i) times the true increment of u_i produces a LOWER bound for Y3. At each sender, output, colour, and receiving sign write v=u_i(z+w)/u_i(z). The scalar expression is

    g_i [q T_i(y+w)v^(-p)+kp T_i(y)v-(q+kp)T_i(y)].

Its infimum over v>0 is

    (p+1)g_i q^eta k^(1-eta)
                  T_i(y)^(1-eta)T_i(y+w)^eta
       -(q+kp)g_iT_i(y).

This proves Y4 without changing the actual v in the original action.

For A>0 set s=S/A. Define the even measurable trial row

    q_Y=k min(1,s^((p+1)/p)).                       (Y5)

If s>=1, the lower bound in Y4 equals (p+1)kA(s-1). If s<1, it equals pkA[s^((p+1)/p)-1]. Comparing with lambda(p+1)A(s-1) gives

    q_Y e-k b_H
       >=lambda(p+1)(S-A)-C Lambda A min(p,(1-s)_+). (Y6)

Indeed, for s<1 the difference is at least -Lambda p A. Convexity of s^((p+1)/p) also bounds it below by
-(p+1)(k-lambda)A(1-s). Taking the better of those two bounds gives Y6. For s>=1 there is no error.

## 3. The full stable mark error is small

TDP's relative first and second derivatives imply

    |D_v log n_i|<=C h^(-1/sigma),
    |D_v^2 log n_i|<=C h^(-2/sigma).

The same lower Hessian bound holds for log T_i. Taylor's formula at y, followed by the paired-sign arithmetic mean, gives

    1/2 sum_(sign=+,-)
       [T_i(y+sign w)/T_i(y)]^eta
                       >=exp(-C |w|^2 h^(-2/sigma)).

The possible linear gradient terms cancel into a cosh factor, which is at least one. Multiplying by g_i T_i K_h and summing proves

    S/A>=exp(-C |w|^2 h^(-2/sigma)),
    (1-s)_+<=min(C |w|^2 h^(-2/sigma),1).          (Y7)

Consequently the error in Y6 integrates over ALL marks:

    int min(p,C |w|^2 h^(-2/sigma))nu(dw)
                          <=C p^(1-sigma/2)/h.    (Y8)

The calculation splits at |w|=sqrt(p)h^(1/sigma); both the small-ball second moment and its complementary rate have this same power. This requires only 0<sigma<2.

The row q_Y may vanish. A strictly positive lower floor can be retained with its actual cost. For p<=exp(-1), set

    ell_p=lambda p,  q_p=max(ell_p,q_Y).           (Y9)

Then ell_p<=q_p<=Lambda. The event q_Y<ell_p requires

    |w|^2>=c p log(1/p)h^(2/sigma),

by k>=lambda and Y7. Since e>=-A, clamping costs at most

    ell_p A int_(|w|^2>=c p log(1/p)h^(2/sigma))nu
      <=C p^(1-sigma/2)[log(1/p)]^(-sigma/2) A/h. (Y10)

This is no larger than the Y8 error. The lower row bound is lambda p, not the original structural lambda. Its degeneration must be retained in any law or communication argument.

## 4. The positive term is the actual common stable action

Write m(y)=n_0n_1/(n_0+n_1). The identity n_i s_i=m gives, for either receiving sign,

    sum_i n_i T_i^(1-eta)T_i(y+w)^eta-m
       =m sum_i s_i[(s_i(y+w)/s_i(y))^(2eta)-1].

Since sum_i s_i=1 and sum_i s_i(y+w)=1, the affine Taylor terms cancel. Let q0=2eta in (1,2). For 0<=t<=beta^(-1),

    t^q0-q0 t+q0-1
       >=q0(q0-1)/2 beta^(2-q0)(t-1)^2.            (Y11)

This follows by integrating the lower bound on the second derivative, exactly as in QFC19. Thus

    (p+1)int mu(dz)int [S(z,w)-A(z)]nu(dw)
                     >=chi_(p,U) A_0(h),          (Y12)
    chi_(p,U)=(1-p)/(1+p)(1+U^p)^(-2p/(1+p)).

Here A_0(h) is the genuine unit common stable tangent action of the frozen observed populations n_i:

    A_0(h)=1/2 sum_i int n_i(y)int
                 [T_i(y+w)+T_i(y-w)-2T_i(y)]nu(dw)dy>=0.

Equivalently its integrand is the paired version of
m sum_i s_i[(s_i(y+w)/s_i(y))-1]^2. No rough row has been identified with this common generator; it enters as the lower bound produced by the pointwise optimization and the original lower bound k>=lambda.

Combining Y6--12 proves the one-age estimate

    int mu int [q_p e-k b_H]nu
       >=lambda chi_(p,U) A_0(h)
                         -C p^(1-sigma/2) E_h/h. (Y13)

On p->0 and p^2 log U->0, chi tends to one. This is a source-subtracted reserve; it is not a second physical common branch that can be spent independently of the left side.

## 5. One row may also optimize a FIXED positive age band

Let 0<h0<H be fixed, and integrate Y2 over h in [h0,H], or any subinterval of it depending deterministically on physical time. Use the same actual u_i, mu, and k throughout. Set

    A_bar=int A_h dh,  S_bar=int S_h dh,
    e_bar=int e_h dh,  b_bar=int b_(H,h)dh.

Apply the same scalar Young bound after this age integration and choose ONE row from s_bar=S_bar/A_bar. Since every h>=h0, Y7 holds with h0 in place of h. The floor argument is unchanged. Hence

    int mu int [q_p e_bar-k b_bar]nu
       >=lambda chi_(p,U)int_(h0)^H A_0(h)dh
          -C p^(1-sigma/2) h0^(-1)int_(h0)^H E_h dh. (Y14)

This is a genuine single-row statement for a fixed positive band. It does not interchange a supremum over rows with the age integral. Its error is small as p tends to zero with h0 fixed, but deteriorates as h0 tends to zero.

## 6. Native use and the precise open obligations

For a source inequality (T+L_k)H_i<=A, the negative G_i' pairs its upper source with a debit bounded by p theta A E_h, because |G_i'|<=p theta g_i. Thus Y13 is compatible with the original signed height equation at the formal instantaneous level. A finite classical realization must still keep the complete original source, the exterior mark debt, and the actual law generated by the chosen q.

There are two distinct remaining problems.

First, Y13 at each h cannot be integrated over a vanishing-age rectangle while choosing a different physical row for each h. The valid common-row version Y14 loses h0^(-1). Replacing the minimum of an age sum by the sum of its minima has the wrong inequality direction. No full-age version with the integrated critical weight is claimed here.

Second, the selected row here is not constrained by GOT/GST's own-height budget. FHK's fixed-height killing and its sink estimate therefore cannot simply be attached to Y14. The actual common carrier for the two feature fields, the changed lower floor ell_p, and any true killing/source terms would all have to be re-established on that new law. Conversely, a row chosen by the source-constrained passive dual need not equal the Young selector.

A shrinking-age graph avoids the multiple-row problem but gives only a multiplicative lower bound with loss C p^(1-sigma/2)/h. The native inverse-power fine estimate is logarithmic in 1/h, so this alone gives no contradiction. The exact one-age and fixed-band estimates are useful surviving bounds; the target resolution still requires a compatible source/age mechanism.
