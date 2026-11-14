# A reference-kernel supersolution pays the complete physical current

Date: 2026-11-14 UTC. Author: /root/covariance_gate.
Abbreviation: **RKP**, version 1.
Status: positive auxiliary theorem and strengthened native reduction;
independent audit requested. The terminal-ground reaction remains open.

The infinite reference-age kernel has enough positive incoming mass to
bound the COMPLETE original physical current by its lower-age face.
Increasing the reference lower age by one fixed structural factor lets
the negative age face absorb this bound. This pays IRA's physical
coefficient covariance without estimating that covariance separately.
The proof retains every original physical receiver and uses no
regularity of the physical row.

## 1. Stable kernel bounds, including its logarithmic inner mass

Write sigma in (0,2), nu(dw)=|w|^(-d-sigma)dw, and use the exact
isotropic stable density p_a of SVS. Set

    K_a(y)=int_a^infinity p_b(y)db/b,   l=a^(1/sigma).

SVS's displayed upper/lower density and derivative estimates imply

    c(l+|y|)^(-d) <= K_a(y) <= C(l+|y|)^(-d),
    |D^j K_a(y)| <= C_j(l+|y|)^(-d-j),  j=1,2,          (RKP1)
    p_a(y)/a >= c(l+|y|)^(-d-sigma).                    (RKP2)

For the upper derivatives, split the age integral at |y|^sigma when
that number exceeds a; integrate the two pieces of SVS12. For the
lower bound integrate p_b only over
[max(a,|y|^sigma),2max(a,|y|^sigma)] and use SVS13.
In particular, for r>=2l,

    int_(l<=|y|<=r/2) K_a(y)dy >=c log[r/(2l)].         (RKP3)

This logarithmic incoming mass is the ingredient absent from a single
fixed stable density.

## 2. A pointwise one-sided bound for every frozen physical row

Let g be the native positive Student ground. More generally it is
enough here that g is positive and bounded, that its first two
logarithmic derivatives are bounded, and that its bounded-translation
ratios are bounded above and below. Fix an arbitrary original row

    lambda_0<=q(v,w)<=Lambda_0,   q(v,w)=q(v,-w).

The row is FROZEN at this v throughout the following generator action.
For fixed W define the velocity test

    f_(a,W)(v)=g(v)K_a(W-v),   y=W-v.

There are structural C_0,C_1, independent of a,W,v and of every
derivative or modulus of q, such that

    -L_q f_(a,W)(v)
       <= C_0 g(v)K_a(y)+(C_1/a)g(v)p_a(y).             (RKP4)

Here L_q is the FULL paired original generator. It is not the
generator of a new continued process.

### Small reference scale, central receiver region

Suppose l<=1 and |y|<=K_* l, where K_* is a structural number to
be fixed below. On |w|<=l, the Hessian of
g(v+w)K_a(y-w) is at most C g(v)l^(-d-2), by RKP1 and the ground
ratio bounds. The paired small action is therefore bounded below by
-C g(v)l^(-d-sigma). On |w|>l, discard only the nonnegative INCOMING
term; the outgoing term is bounded below by the same quantity.
Thus

    L_q f_(a,W)(v)>=-C g(v)l^(-d-sigma).                (RKP5)

RKP2, with |y|<=K_*l, bounds the right side by
-(C_(K_*)/a)g(v)p_a(y). No actual physical receiver was removed from
the current; its positive sign was used in a pointwise lower bound.

### Small reference scale, intermediate receiver region

Fix a small structural r_0<1/4. Put r=|y|<=r_0, and suppose r>=2l.
For |w|<=r/2, RKP1 and the ground bounds give

    |D_w^2[g(v+w)K_a(y-w)]|<=C g(v)r^(-d-2).

The paired inner contribution is bounded below by
-C Lambda_0 g(v)r^(-d-sigma). The outgoing contribution from every
|w|>r/2 has that same lower bound.

Retain, among the outer incoming marks, w=y-z with
l<=|z|<=r/2. Then r/2<=|w|<=3r/2, q>=lambda_0,
g(v+w)>=c g(v), and RKP3 applies. Consequently the FULL generator
satisfies

    L_q f_(a,W)(v)
       >=g(v)r^(-d-sigma)
             [c lambda_0 log(r/(2l))-C Lambda_0].        (RKP6)

Choose K_*>=2 so large, depending only on the displayed structural
data, that the bracket is nonnegative whenever r>=K_*l.
Hence this entire intermediate region outside the central region
has L_q f>=0. The choice may be large at high ellipticity contrast;
it is fixed and independent of the native index and the observation
floor.

### Remaining parameter regions

If |y|>=r_0, restrict the paired inner calculation to |w|<=r_0/2.
All relative kernel derivatives there are bounded by a structural
constant from RKP1. The complementary physical mark measure is
finite; retain its incoming positivity and bound its outgoing part
by C g(v)K_a(y). This proves L_q f>=-C gK_a.

If l is bounded below by a structural positive number, the same
argument uses bounded relative kernel derivatives everywhere and
splits physical marks at a fixed radius. It again gives
L_q f>=-C gK_a. Together these cases cover any overlap between the
central and intermediate regions and all a>0. Combining with RKP5
and RKP6 proves RKP4.

The test is smooth with finite paired-small action at each a>0.
Its full large action is well defined: the ground is bounded and
K_a is bounded at this positive a. The proof used increment
evenness in the paired inner regions and the stable lower bound
in the retained outer incoming region; it did not replace q by a
constant row.

## 3. Exact physical-current transfer in IRA

Use the SAME original parent M_t and immutable I as IRA. Let k(W)
be either IRA's terminal weight or LGR's logarithmic terminal weight,
and retain h(F), F=X+tau W+epsilon Z. For a reference lower age a>0,
the observation measure is

    E_N Phi=z^(-1)E_(M_t,Z) int K_a(y)
          g(V)k(V+y)h(F)Phi(F,I)dy.

Let u be this experiment's own unrestricted posterior and r=I-u(F).
At a positive physical cutoff, shift y to y-w in the complete
receiving term of IRA11. The quantities W=V+y, F, k(W), and r are
then the SAME in the incoming and outgoing expressions. The exact
identity is

    J = -z^(-1) E_(M_t,Z) int k(W)h(X+tau W+epsilon Z)
          [I-u(X+tau W+epsilon Z)]^2
                L_q^v[g(v)K_a(W-v)]_(v=V) dW.           (RKP7)

The coefficient remains frozen at the ORIGINAL parent V. No shift
of q, of the parent law, or of the actual continuation has occurred.
This identity acts on a positive observation kernel rather than
differentiating the posterior.

At each fixed positive a floor, the paired-small kernel action has
an integrable absolute bound C_a g(V)K_a(W-V). For the full large
part, integrate its positive receiving term first: IRA5 or LGR3
bounds the K_a convolution against k uniformly at the receiving
velocity. The original large-mark measure is finite. These bounds
justify Fubini and the full cutoff passage in RKP7; they are also
consistent with the already proved IRA fixed-floor chain rule.

Define the UNNORMALIZED same-posterior face

    L_a=E_(M_t,Z) int p_a(y)g(V)k(V+y)h(F)|I-u(F)|^2dy.

Multiplying RKP4 by the nonnegative remaining factors in RKP7 gives
the structural complete-current estimate

    J <= C_0 R+(C_1/(a z))L_a.                          (RKP8)

This estimate includes the whole physical current. It therefore
pays the physical coefficient covariance together with whatever
negative physical receiving forms were used in PRC's separate
decomposition. It does not assume that covariance is zero or has
one sign.

## 4. A fixed age acceleration absorbs the physical face cost

Choose one fixed A>=1 and replace IRA's reference lower age tau by

    a(tau)=A tau.                                      (RKP9)

All other definitions, including z=log(tau_*/tau), stay the same.
Since d_tau K_(A tau)=-p_(A tau)/tau and
div_y(y K_(A tau))=sigma p_(A tau), the exact full risk identity is

    R'=J-S+R/(tau z)
                -(sigma+1)L_(A tau)/(tau z)-D_k/tau.    (RKP10)

The genuine source floor remains positive for this fixed A: restrict
reference age to a structural interval above AH in the existing
compact source-kernel proof. The fine budget and receiving upper
bounds remain valid, since K_(A tau)<=K_tau. Their constants are
independent of the fine range; the positive source constant may
depend on the fixed A.

RKP8 gives

    R'<=C_0 R-S+R/(tau z)
          -[sigma+1-C_1/A]L_(A tau)/(tau z)-D_k/tau.     (RKP11)

Fix A>=max(1,2C_1/(sigma+1)). Then

    R'<=C_0 R-S+R/(tau z)
          -(sigma+1)L_(A tau)/(2tau z)-D_k/tau.          (RKP12)

No native vanishing error was needed to pay the physical current.
The estimate is uniform in epsilon and the native model. A large
but structural A is chosen BEFORE any fine range or native limit.
It does not consume a Bellman control margin, since it is only an
independent observation-reference parameter.

## 5. The remaining signed native obligation

This reduces the accelerated IRA route to the terminal-ground
reaction alone. For example it would suffice to establish, with
a structural C_2 and native-vanishing fixed-floor error,

    int_T int_(tau_f)^(T-a_birth) z exp[-(C_0+C_2)tau]
               [-D_k/tau]
      <=int_T int_(tau_f)^(T-a_birth) z exp[-(C_0+C_2)tau]
          [(sigma+1)L_(A tau)/(2tau z)+C_2 R]
             +E_native,                               (RKP13)

uniformly in the required fine prefixes. The symbol a_birth is
the original first-source strip endpoint, distinguished here from
the reference age. IRA's exact integrating-factor argument would
then force the incompatible c/log(1/tau) fine lower floor.

RKP13 is NOT proved. LGR's frozen Cauchy calibration cautions that
the ground reaction cannot be removed merely from tail decay or
the same lower-age face. Any proof must use genuine native
chronology, a different favorable term, or another structural
property absent from that calibration. The original target remains
unresolved.

Exact dependencies:

- SVS v1, `9dce9829c633bccbe2fe62fb62fa0976eafd9fa4`:
  the exact stable density, lower bound, and first two derivatives.
- IRA v1, `7efbe8391d8029c7603886bca2c22c2c7f0bf4b5`:
  the original population, current, source, and full age identity.
- LGR v1, `ea96b762f3e149070b11a179da878d81ca5f87e4`:
  the optional logarithmic terminal weight and its fixed-floor
  legality, source/fine upper bounds, and scoped reaction test.

The one-sided kernel estimate, exact receiving shift, and absorption
are proved here and require no variable-coefficient heat kernel.
