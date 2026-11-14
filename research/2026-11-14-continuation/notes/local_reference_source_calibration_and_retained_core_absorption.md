# Local reference-source calibration and retained-core absorption

Date: 2026-11-14 UTC. Author: /root/covariance_gate.
Abbreviation: **RLC**, version 1.
Status: positive same-posterior current estimate and exact calibration
interface; independent audit requested. The far reference reaction remains.

RLS localizes the reaction at delta=c tau^(1/(sigma+1)). Retaining RKR's
physical square improves the paid radius by a logarithmic factor. The
remaining risk clock is integrable in physical time and therefore does
not alter the critical 1/z fine lower floor. This calculation keeps the
ONE original IRA posterior. A separate formula quantifies the cost of
refitting the genuine receiving source, without discarding that cost.

## 1. A finite additive channel in the exact weighted experiment

Keep RLS's experiment, notation and original posterior u. Write

    G=g(V)k(W)h(F),  W=V+y,  F=X+tau W+epsilon Z,
    G_w=g(V+w)k(W+w)h(F+tau w),
    R_w=G_w/G,  r=I-u(F),  Delta_w u=u(F+tau w)-u(F).

The reference increment y is held fixed in this physical receiving
description. Let b(w)dw be any finite nonnegative even ADDITIVE channel
supported in B_1. It is independent of all hidden parent coordinates.
Set

    ell_b=int b(w)dw,       m_2(b)=int |w|^2 b(w)dw,
    D_b=E_N int b(w)R_w|Delta_w u|^2dw.                         (RLC1)

The SAME-observation receiving source of RLS is exactly

    S_b^IRA=E_N int b(w)R_w|I-u(F+tau w)|^2dw.                   (RLC2)

Indeed changing W to W+w in this expression yields RLS3--4, with the
same k, h, u, and every reference velocity. No physical row is shifted.

All fixed grounds have uniformly bounded first two logarithmic
derivatives. For |w|<=1 this implies

    c<=R_w<=C,  |R_w-1|<=C|w|,
    |int b(w)(R_w-1)dw|<=C m_2(b).                             (RLC3)

The last estimate uses the evenness of b and the paired second
difference of G, before any expectation or posterior operation.

Expanding RLC2 gives exactly

    S_b^IRA=ell_b R
       +E_N[r^2 int b(w)(R_w-1)dw]
       -2 E_N int b(w)(R_w-1)r Delta_w u dw+D_b.              (RLC4)

The unweighted cross term vanishes because b is additive and
E_N[r|F]=0. Therefore for any fixed eta>0,

    S_b^IRA <= [ell_b+C_eta m_2(b)]R+(1+eta)D_b.              (RLC5)

This is the finite-channel version of the retained-core algebra. In
particular the outgoing mass ell_b is displayed. It is not folded into
a nonexistent vanishing calibration error.

## 2. The exact refitted-source calibration has no outgoing-mass term

Let nu_b be the finite receiving experiment in RLC2, with output
F'=F+tau w and weight R_w, and let v_b(F')=E_(nu_b)[I|F'] be ITS
posterior. Its calibration to the original u satisfies

    C_b:=int p_(nu_b)(f)|u(f)-v_b(f)|^2df
         <=(1+eta)D_b+C_eta m_2(b)R.                         (RLC6)

Here is a direct proof retaining the whole ground perturbation.
Let J_0 be the unweighted joint measure N(dlatent)b(w)dw, mapped to
F'=F+tau w, and J the same measure multiplied by R_w. Write p_b^0
and p_b for their output densities. RLC3 gives c p_b^0<=p_b<=C p_b^0.
Under J, let tilde v_b(F') be the conditional mean of u(F). Then

    p_b(f)[v_b(f)-tilde v_b(f)]
        =int_(F'=f)(R_w-1)[I-u(F)]dJ_0.                     (RLC7)

The term with multiplier one is zero: after fixing F and w, the
conditional residual I-u(F) has mean zero. Conditional Cauchy--Schwarz,
RLC3 and then integration in f give

    int p_b|v_b-tilde v_b|^2
       <=C int (R_w-1)^2|I-u(F)|^2dJ_0
       <=C m_2(b)R.                                        (RLC8)

Conditional Jensen under J gives

    int p_b|u(F')-tilde v_b(F')|^2<=D_b.

Combining the two terms by weighted Young proves RLC6. This is also
valid when one color is absent. It does not require a lower bound on
either color density or any regularity of the physical coefficient.

The Brier identity remains exact:

    S_b^IRA=Risk(nu_b)+C_b.                                 (RLC9)

Thus a refitted source posterior can be introduced only with RLC6's
finite-difference cost. In particular RLC6 does not assert that the
source risk is smaller than the original risk.

## 3. Pay the reaction through the logarithmically enlarged radius

Fix a small structural theta_abs>0 and take RLS's inner radius

    delta=c_0 tau^(1/(sigma+1)).

Choose another structural c_1>0, to be decreased below, and put

    rho=c_1 (tau z)^(1/(sigma+1)).                           (RLC10)

At sufficiently small structural tau, rho<1/4 and rho>=8delta. Let
chi be a smooth even cutoff equal to one on B_1 and zero outside B_2,
and use

    b_(delta,rho)(w)
       =c_b(delta^2+|w|^2)^((1-d)/2)chi(w/rho).             (RLC11)

The coefficient c_b is fixed and positive. Direct polar integration
and the same two-region estimate as RLS9 give

    ell_b<=C rho,       m_2(b)<=C rho^3,
    b(w)|w|^(d+sigma)<=C rho^(sigma+1).                     (RLC12)

RLS's logarithmic incoming-mass proof applies unchanged on
delta<=|y|<=rho/2: restrict the receiving reference increment to
|y'|<=delta/4, so that w=y-y' lies in the plateau of the cutoff.
Consequently

    A_k[delta<|y|<=rho/2]/(tau z)
                       <= C/(tau z) S_b^IRA.              (RLC13)

The constants in RLC13 are independent of rho, delta, tau and the
native index. The original sender ground has bounded translation
ratios on this entire support.

Since q>=lambda_0, the actual small square in RKR3 bounds

    D_b<=C rho^(sigma+1) D_sm(q).                          (RLC14)

Use RLC5 and rho^(sigma+1)=c_1^(sigma+1) tau z in RLC13.
Choose c_1 small enough to spend, for example, no more than one
quarter of the retained RKR coefficient c_sm. Together with RLS5,
this proves the pointwise SAME-posterior estimate

    A_k[|y|<=rho/2]/(tau z)
       <= theta_abs L_a/(tau z)+(c_sm/4)D_sm(q)
                    +C (tau z)^(-sigma/(sigma+1)) R.       (RLC15)

The m_2 term is harmless: rho^3/(tau z) is a structural multiple
of rho^(2-sigma), hence bounded because sigma<2. It can be absorbed
in the displayed risk clock on this fine interval.

The new clock is integrable:

    int_0^tau_0 (tau log(tau_*/tau))^(-sigma/(sigma+1))d tau
                                                        < infinity. (RLC16)

Multiplying the remaining risk inequality by the associated bounded
positive integrating factor therefore preserves the critical 1/z
scale. This is stronger than paying the term by C R/(tau z).

RLC15 pays the absolute reaction on the stated region. The complete
current still retains the exact term A_k[|y|>rho/2]/(tau z), or the
corresponding signed far term if its sign is later used. No original
physical receiver, large physical mark, or reference tail is deleted.
The large physical receiving square in RKR is untouched by this step.

## 4. The full RLS observed source is one genuine receiving half

This section applies to RLS's b_delta supported in B_4; the same proof
applies to the smaller channel RLC11. It concerns IRA's subexponential
k or the Student k=eta variant from RLS14, not the logarithmic k of LGR.

Let H_b(v,W) be RLS4. Define a desired ORIGINAL receiving density

    D_b(v,W)=H_b(v,W)k(W)/(z g(W)).                         (RLC17)

After adding the reflected density, the whole original mark channel is

    a_b(v,dw)=c_*[D_b(v,v+w)+D_b(v,v-w)]dw.                (RLC18)

It is increment even. There are uniform structural bounds

    [D_b(v,v+w)+D_b(v,v-w)]|w|^(d+sigma)<=C,
    int a_b(v,dw)g(v+w)/g(v)<=C.                          (RLC19)

Thus c_*>0 may be chosen once so the whole channel fits within a
reserved original lower-row fraction, and its whole natural rate is
bounded. The first marked half of this actual channel, after the
receiving g weight, has exactly c_* times the focal source measure
whose h(F)|I-u(F)|^2 loss is S_b^IRA. The reflected half is retained
in the law and in the full nonnegative fidelity estimate.

For completeness, the kernel estimates proving RLC19 are

    H_b(v,v+y)<=C g(v) z(delta+|y|)^(1-d),     |y|<=8,
    H_b(v,v+y)<=C g(v)|y|^-d,                 |y|>8.       (RLC20)

The second follows from compact support of b. For the first, use
bounded g translations and split the convolution of
(delta+|w|)^(1-d)1_(|w|<=4) with (l+|y-w|)^-d at
|w-y|=|y|/2 and |w|=4delta. The local K_a integral is O(z).
When d>1 the complementary radial integral is O((delta+|y|)^(1-d));
when d=1 the first factor is bounded and the entire local K_a mass is
O(z). These estimates use delta>=16l, already arranged in RLS.

On |y|<=8 the ground ratios are bounded, and multiplication of the
first bound by |y|^(d+sigma)/z gives a uniform coefficient. On |y|>8
use the elementary native-ground bound

    g(v)k(v+y)|y|^sigma/g(v+y)<=C.                         (RLC21)

For soft k this is RFS's zero-derivative ratio estimate; for k=eta
it follows from its Student powers by the same split between
|v|>=|y|/2 and |v+y|>=|y|/2. The reflected term is identical with
y replaced by -y. This proves the first part of RLC19. The local
natural rate is bounded directly from RLC20 and polar integration.
The large natural rate is bounded by the native Student estimate
int_(|w|>1)g(v+w)nu(dw)<=C g(v). This proves the second part.

The whole-channel TGS receiving identity therefore applies to h_I:
the marked source in RLC17 has integrated h_I at most C d_j, and
its genuine later descendants have the corresponding linear
fixed-reward fidelity. This one-channel realization avoids assuming
an unpaid instantaneous curvature estimate after two successive
artificial receiving operations.

FPT's pointwise positive-age trace also applies to this marked source.
Its descendant comparison retains u(T,tau) frozen, and its refitting
still has the EXACT additional excess from FPT13. RLC6 pays the
instantaneous source's excess; it is not a statement about that later
excess under the full physical continuation.

## 5. Remaining obligation

The near reaction now has a complete same-posterior payment through
rho=c_1(tau z)^(1/(sigma+1)), with a structural integrable risk clock.
On larger reference increments, RLS's source comparison and RLC17's
genuine source realization remain available. Paying their actual
positive-age calibration or their signed spatial transport is still
necessary. No feedback source has been added, and no new fine budget
has been assumed. The exact target is unresolved.

Exact source bindings:

- RLS v1, `a2fec1036256328c72a06595d6f54bba2749785b`.
- RKR v1, `bab46f6afa2c623590d1bcb012530cd2bbad71a4`.
- RKP v1, `d2e192bdf1acc218c770f314434f07260a7b53a8`.
- TGS v1, `68af9ef1ce1eaaeb3cc2671706463ecf7b1463e5`.
- RFS v1, `1750efea8807ec9b854825811418703fdaf4d52e`.
- FPT v1, `6b6e4af31789ff42e0559ae75ef24980871bb171`:
  its exact full natural-law trace and FPT13 calibration
  identity; this note invokes no later-posterior identification.
