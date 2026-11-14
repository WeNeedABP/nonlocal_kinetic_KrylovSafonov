# Near-mark ground mismatch and its far-output tail

Date: 2026-11-14 UTC. Author: /root/repo_setup.
Abbreviation: **NGM**, version 3.
Status: positive near-mark estimate and exact pointwise far-tail
obstruction. No integrated native-current counterexample is claimed.

This tests IAG15 on the actual ground factors. Its paired near marks
can be paid by an arbitrarily small lower-reference-face fraction.
The outer part cannot be estimated pointwise by that face and the
RHP potential alone: output translation can remove the fast terminal
weight in a way the physical velocity jump does not.

## 1. Exact common convention

Use IAG's fixed positive a,tau,z and actual likelihood

    mathsfK=g(V)K_a(Y)k(W)/(z tau^d),    Y=W-V.

The mismatch for a symmetric physical mark w is

    E_w^phys=1/(2z tau^d) {
       K_a(Y-w)[k(W)g(V+w)-g(V)k(W-w)]
      +K_a(Y+w)[k(W)g(V-w)-g(V)k(W+w)] }.           (NGM1)

Original q(V,w) is frozen at its parent, even in w, and bounded
between its structural ellipticity constants. Assume the first two
relative derivatives of g,k are bounded, as for the native Student
g and the stated soft-exponential or Student terminal weights.

## 2. The paired inner mismatch is paid by the lower face

Set l=a^(1/sigma) and s=min(r_0,l+|Y|), where r_0 is one fixed small
structural number. On |w|<=s/4 define

    A(w)=K_a(Y-w)[k(W)g(V+w)-g(V)k(W-w)].

The square bracket vanishes at w=0. Its absolute value is at most
C g(V)k(W)|w|, and its first two derivatives are bounded by
C g(V)k(W) on this ball. RKP's exact relative derivative bounds
for K_a therefore give

    |D_w^2 A(w)|<=C g(V)k(W)K_a(Y)/s.

Indeed the second derivative of K multiplies the vanishing bracket,
so it contributes |w|/s^2 rather than a bare 1/s^2. Paired Taylor
then yields

    |A(w)+A(-w)|
               <=C g(V)k(W)K_a(Y)|w|^2/s.

Integrating the FULL paired inner action against q(V,w)nu(dw) gives

    |int_(|w|<=s/4) q(V,w)E_w^phys nu(dw)|
                        <=C mathsfK s^(1-sigma).     (NGM2)

For every eta>0,

    C s^(1-sigma)
          <=eta p_a(Y)/(a K_a(Y))+C_eta.             (NGM3)

For s=l+|Y| this follows from p_a/(aK_a)>=c s^(-sigma) and the
elementary splitting at a small eta-dependent s. When s=r_0 the
left side is bounded. This covers every sigma in (0,2); no finite
first moment of the stable mark measure is used.

Let B_a=E_N[(I-u)^2 p_a(Y)/K_a(Y)] for the SAME posterior. Multiplying
NGM2--3 by its actual loss and integrating proves

    |int nu(dw) E_[inner mismatch](q(I-u)^2)|
                          <=(eta/a)B_a+C_eta R.      (NGM4)

Here the left notation means exactly the inner portion of NGM1;
there is no new expectation law. At a=A tau its first term is
eta/[A(sigma+1)] times the original lower face
(sigma+1)B_a/tau. Thus this part can be absorbed with an explicitly
chosen fraction. The complement |w|>s/4 is still present and has
not been removed from the full current.

## 3. A direct pointwise outer comparison is false

Take q identically one, fix a>0 and tau=a/A, and use the native
Student ground g(v)=<v>^(-d-sigma), exactly as pinned in RBE1.
Thus the sender exponent is m_g=d+sigma. Let the terminal k be IRA's
actual k(w)=exp(-<w>^beta), 0<beta<1; the argument also applies to Student
k(v)=<v>^(-m) when m>2d+sigma. Take

    V=W=R e,       Y=0,       R increasing to infinity.

The harmless common factor 1/(z tau^d) is suppressed below. Write

    f_R(w_out)=K_a(w_out-R e)k(w_out).

The complete output action at w_out=R e is L_0 f_R(R e). Incoming
outputs |w_out|<=1 correspond to marks of size comparable to R.
The full stable K_a tail is comparable to R^(-d) there, and the
stable mark density is comparable to R^(-d-sigma). Hence

    L_0 f_R(R e)>=c R^(-2d-sigma)-C_a k(R e).        (NGM5)

To verify the negative remainder, use the paired Taylor bound on
marks |w|<=1; the first two relative derivatives of k and the
positive-floor derivatives of K_a bound it by C_a k(R e).
On larger marks keep the nonnegative incoming term and bound the
outgoing term by the same quantity. Thus no tail cancellation was
presumed in NGM5.

In contrast the complete physical gK action at Y=0 has

    |L_0^v[g(v)K_a(R e-v)]_(v=R e)|<=C_a g(R e).     (NGM6)

The paired small marks use bounded relative derivatives. For large
marks, K_a(w)nu(w)<=C_a|w|^(-2d-sigma), and convolution of this
integrable faster tail with g is bounded by C_a g. This gives NGM6
uniformly in R. In particular the actual RHP V_ref at Y=0 is bounded
by C_a, uniformly in R. The exponent matters: the far physical
incoming ratio scales as R^(m_g-2d-sigma)=R^(-d) for this native g.
For a different sender exponent m_g>2d+sigma that boundedness would
not follow; no such broader claim is made here. In the Student
terminal calibration m>2d+sigma also ensures m>m_g.

By IAG15 the full integrated mismatch is physical action minus
output action. Equations NGM5--6 imply

    int E_w^phys nu(dw)
       <=-c g(R e)R^(-2d-sigma)+C_a g(R e)k(R e).

Therefore, for large R,

    [-int E_w^phys nu(dw)]/mathsfK
                    >=c_a R^(-2d-sigma)/k(R e),      (NGM7)

up to the fixed common normalization. The right side diverges for
the stated fast terminal weights, whereas V_ref and p_a(0)/K_a(0)
remain bounded at this fixed a. Thus no pointwise estimate of the
form

    -int E_w^phys nu(dw)<=mathsfK[eta V_ref+C_eta]

can hold uniformly in the latent V,W for these actual kernels.
The responsible marks lie in the retained outer region, near the
large shift taking W back to the terminal-weight core.

## 4. Exact scope of the conclusion

NGM7 is a pointwise kernel check, even at constant q. It does not
assert that a native colored population can place arbitrary loss
on this latent configuration, nor that the integrated mismatch is
unpayable. Integrating other outputs, the IAG terminal force, the
true posterior loss, and the physical positive incoming potential
may create cancellations. Those terms cannot be replaced by the
false pointwise domination above.

There is an exact matched scalar calibration of this distinction.
Suppose the frozen parent coefficient is ONE scalar Q multiplying
ALL stable marks. It may vary with the parent but is held fixed in
its original generator. Define, with all prefactors retained,

    E_g=k(W)[K_a(Y)L_0g(V)+Gamma_0(g(V),K_a(W-V))]
                                               /(z tau^d),

where this Gamma shifts V and Y oppositely, keeping W fixed.
Then the full physical/output difference and IAG's terminal force
satisfy

    E^phys=E_g-mathsfE_a.                            (NGM8)

Thus, writing B_Q for the Q-weighted loss against
g(V)k(W)p_a(Y)/(a z tau^d), P_H,Q for the same loss against
g(V)k(W)H_a(Y)/(z tau^d), and P_g,Q for the loss against Q E_g,
the COMPLETE original physical current is exactly

    C_phys=B_Q-P_H,Q-P_g,Q.                          (NGM9)

Indeed expand L_0[g(V)K_a(W-V)] and use
L_0K_a=-p_a/a+H_a. The terminal output commutator has canceled in
this whole matched calculation. RKP estimates the original gK
action directly; NGM9 does not assert a new standalone absolute
bound for P_g,Q. It also does not cancel the actual characteristic
terminal dilation Y.grad log k(W)/tau. For q_w varying with the
mark, the extraction of one scalar times L_0 is unavailable.
NGM8--9 show explicitly why the pointwise outer failure NGM7
does not contradict a whole matched-current cancellation.

The result therefore leaves a precise remaining task: use the full
outer mismatch with the actual forced amplitude and native loss,
or prove a genuinely integrated estimate. The near-mark part is
already paid by NGM4. The full-mark amplitude diagonal remains a
separate obligation. No previously spent RKR square was reused.

Exact dependencies: IAG v2 `307e76b86c07e61a57a6605420b1705007251734`;
RKP `d2e192bdf1acc218c770f314434f07260a7b53a8`;
RHP `c20cfd466465cf2bb12bb6f939a0df2a41602ab0`;
RBE `4b0ab86d1c1b91b6762a6d1ffba6a3ef03f7d9a6` for the exact native
sender exponent, and IRA `7efbe8391d8029c7603886bca2c22c2c7f0bf4b5`
for the actual fast terminal weight.

Provenance: /root requested a direct check of whether the actual
physical/output ground mismatch can be paid by the favorable
reference potential. The paired near-mark estimate and far-output
kernel check above were derived here. No target counterexample or
resolution is claimed.
