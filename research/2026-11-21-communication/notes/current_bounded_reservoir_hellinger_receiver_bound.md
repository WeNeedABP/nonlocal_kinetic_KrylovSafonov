# BHR36 — Bounded reservoir and Hellinger payment of conditional receivers

21 November 2026. Author: `/root/contact_current`.
**Candidate strengthening of CDR36; independent audit requested.**
The unrestricted target remains open. Frozen CDR36
`90656a8601bd80b27717fae33150dd76c5e40b40` remains unchanged.

The rational bounded reservoir avoids CDR's positive-power tail restriction.
Its mixed physical-height commutator is paid by the Hellinger expression
`(sqrt(K_post/K_pre)-1)^2`. This needs an upper relative bound for K but
only a LOWER relative bound for sqrt(K). The actual selected receiver
mean can then be bounded by the entrance height plus elapsed source,
with a structural positive source-mass floor at the natural kinetic scale.

## 1. Law and exact observer retained from CDR

Use the same actual HSP35 v2 law, full physical row, finite cadlag
nonnegative height H, bounded-cap supermartingales, conservative legal
strip, and predictable sender marking as CDR Sections 1--5. HSP source
`fe42198eb3ab21c7ab8715666a791b6ec58385e8` and root audit
`4b7feb677d0406be381122d05ae460d3480e22d3` were read in full.
The following uses actual semimartingale calculus, with no assertion
that the separate singular control state is carried by the particle.

Let `Delta=t-s=epsilon^sigma`, `e=Delta epsilon`, and let z be known at s.
Use the NORMALIZED full stable-tail Student kernel with

    m=d+sigma,
    K_e(x)=c_m e^(-d)<x/e>^(-m),
    K_a=K_e(y-X_a-(t-a)V_a),
    K_a^z=K_e(y-X_a-(t-a)z),
    K_s^*=K_e(y-X_s-Delta V_s).                       (H1)

For a bounded compactly supported receiving density rho, define
`rho_(epsilon,z)(u)=epsilon^(-d)rho((u-z)/epsilon)` and

    j_(epsilon,z)(v)
       =c_0 epsilon^(-sigma)<(v-z)/epsilon>^(-2(d+sigma)),
    J(v)=<(v-z)/epsilon>^(-3(d+sigma)).               (H2)

The same small structural c_0 makes `j rho_(epsilon,z)` a subkernel
of the original full row. No physical jump is suppressed.

Fix R>=1 known at time s and mark this channel with sender factor

    w_R(H_pre)=(R/(R+H_pre))^2.

Every selected birth tau receives the SAME source observation
`O=X_tau+(t-tau)z+e Z_m` as CDR. In particular the observation depends
only on birth time and position, and the exact unweighted receiving
density remains rho_(epsilon,z). Define B_s(y), Q_s(y) by CDR R4 for
THIS marking rule. The claim is

    c exp(-2A Delta/R) K_s^* J(V_s) w_R(H_s)
         <= B_s(y) <= C K_s^*,
    Q_s(y)<=C K_s^*[R+A Delta].                     (H3)

The same birth-time lower mass density has an additional factor
`epsilon^(-sigma)`. All selected births and their actual heights are
included. There is no later receiving-velocity product claim.

In particular choose the PAST-KNOWN reservoir size

    R=1+H_s+A Delta.                                (H4)

Then `w_R(H_s)>=1/4`, `A Delta/R<=1`, and

    B_s(y)>=c K_s^* J(V_s),
    Q_s(y)/B_s(y)<=C J(V_s)^(-1)[1+H_s+A Delta].    (H5)

When `|V_s-z|<=B epsilon`, the penalty J(V_s)^(-1) is structural.
Thus both the positive micro-source mass and the conditional receiver
mean have the stated natural scale, with no initial height moment or
positive-power parameter. For a mixture of pasts with a common bound
on H_s, a single common R above that bound may be used.

## 2. A retained bounded-reservoir debit

For `f_R(h)=R h/(R+h)` put

    D_R(h,h')=f_R(h)+f_R'(h)(h'-h)-f_R(h')
             =R^2(h'-h)^2/[(R+h)^2(R+h')].           (H6)

The exact increment estimate from HMC/HCL is

    |f_R(h')-f_R(h)|^2<=R D_R(h,h').                 (H7)

For every a>0 and every h,h'>=0,

    (a-1)[f_R(h')-f_R(h)]
       <=D_R(h,h')/2+C R(sqrt(a)-1)^2.              (H8)

Indeed, on `|a-1|<=1/2`, Cauchy--Young and H7 give
`D_R/2+(R/2)(a-1)^2`, and `(a-1)^2<=C(sqrt(a)-1)^2`
on that bounded interval. On its complement use
`|f_R(h')-f_R(h)|<=R` and
`|a-1|<=C(sqrt(a)-1)^2`. A single numerical constant works.

At a physical jump set `a=K_post/K_pre`. The actual product formula
for `K f_R(H)` then retains the jump contribution

    -K_pre D_R/2+C R K_pre(sqrt(a)-1)^2.             (H9)

Pure vertical jumps have a=1 and are favorable; the continuous height
quadratic term is nonpositive. The decreasing part of the actual height
supermartingale also has the favorable sign. These are actual-path
facts, not localizations of the abstract singular activity measure.

The physical Hellinger term has the exact complete-row identity

    K integral (sqrt(K_post/K)-1)^2 k nu
                      =L_k K-2 sqrt(K)L_k sqrt(K).   (H10)

The physical linear compensators cancel. CPH's full-tail estimate at
exponent m=d+sigma gives `|L_k K|<=C ((t-a)/e)^sigma K`.
BRR's LOWER Student estimate, valid even below the integrable exponent
range, gives

    L_k sqrt(K)>=-C ((t-a)/e)^sigma sqrt(K).

Thus H10 is at most `C ((t-a)/e)^sigma K`. In the product drift,
`f_R L_k K<=R|L_k K|`, while `f_R'<=1` makes the ordinary height
source at most `A K`. At fixed bounded cap of the actual H, localize
and use HSP's transported physical cutoff argument. The complete
debit estimate is therefore

    E[sum_(s<a<=t) K_(a-)D_R(H_(a-),H_a)|F_s]
                            <=C K_s^*[R+A Delta].  (H11)

For clarity, the bounded cap here is only a device to justify applying
the actual semimartingale formula; it is distinct from the fixed
reservoir parameter R. Increase that cap after the calculation and
use conditional Fatou for the nonnegative jump debits. The initial
reservoir is at most R. Conditional mass comparison gives
`E[K_a|F_s]<=C K_s^*`, and the integrated physical coefficient is
bounded since `Delta^(1+sigma)/e^sigma=1`.

Only exponent m and the lower estimate for exponent m/2 occur. There
is no need for an upper relative estimate for K raised to a power
greater than one. This is the specific improvement over CDR R7--12.

## 3. Paying the true receiver first moment

BRR's exact elementary inequality is

    w_R(h)h'<=6D_R(h,h')+2R.                        (H12)

As in CDR, the source exponent in H2 gives simultaneously

    p_0(v,u)K_a(x,u)/K_a(x,v)<=C,
    j_(epsilon,z)(v) integral rho_(epsilon,z)(u)K_a(x,u)du
                                  <=C epsilon^(-sigma)K_a(x,v), (H13)

on the compact receiving support, uniformly in y and all senders v.
Multiply H12 by `p_0 K_post`, condition on the original path, and
sum actual physical jumps. The first term is paid by H11. The second
has exactly the physical compensator in H13. Consequently

    E[sum_selected H_tau K_tau(post)|F_s]
                                   <=C K_s^*[R+A Delta]. (H14)

At a selected receiver `|V_tau-z|<=R_0 epsilon`, so K_tau(post) and
K_tau^z are uniformly comparable. This gives the Q upper bound in H3.
All actual receiving heights remain in the estimate.

## 4. Positive source output mass and its denominator

The exact birth-time/source-output mass density is

    b_a(y)=E[j_(epsilon,z)(V_a)w_R(H_a)K_a^z|F_s].

As in CDR R20,

    j_(epsilon,z)(v)w_R(H)K_a^z
      >=c epsilon^(-sigma)K_a J(v)w_R(H),
    j_(epsilon,z)(v)w_R(H)K_a^z
      <=C epsilon^(-sigma)K_a.                     (H15)

Apply the full inverse-power product inequality of BRR with beta=2
to the physical test `F_a=K_a J(v)`. Its material derivative is zero.
The paired-small-mark/negative-large-mark proof in CDR R21 gives
`L_k(F_a^(1/3))>=-C epsilon^(-sigma)F_a^(1/3)`.
The complete lower comparison yields

    E[K_a J(V_a)w_R(H_a)|F_s]
         >=c exp(-2A Delta/R)K_s^*J(V_s)w_R(H_s).    (H16)

After integrating H15 over a, H16 proves the lower B bound in H3;
the physical mass upper comparison proves the other bound. Thus the
denominator is the SAME actual source-output mass as in H14. H4--5
follow directly. A random R or z chosen from F_s is frozen for this
experiment; conditional proofs first fix their realized values.

The time-disintegrated receiving mean obeys the corresponding version
of CDR R26. Specifically, if `q_a(y)` is its height density, then

    (1/Delta) integral_s^t q_a(y)/b_a(y) da
       <=C J(V_s)^(-1)[1+H_s+A Delta]               (H17)

under H4. The bound is an average over birth times, not a pointwise
receiving-height assertion. Two colors with identical z and epsilon
and bounded entrance penalties have a common positive-measure set of
good ages for each output.

## 5. Exponential reservoir variant and the exact remaining issue

There is also a bounded exponential version. For theta>0 let

    f_theta(h)=1-exp(-theta h),
    D_theta(h,h')=exp(-theta h)
                   [exp(-theta(h'-h))-1+theta(h'-h)].

The elementary inequality

    |f_theta(h')-f_theta(h)|^2<=2D_theta(h,h')

follows by putting `r=exp(-theta(h'-h))` and using
`(1-r)^2<=2 max(1,r)[r-1-log r]`; the prefactor
`exp(-theta h) max(1,r)` is at most one. H8 therefore holds with
an absolute reservoir bound, while the source cost is `theta A K`.
Moreover

    exp(-theta h)h'<=(D_theta(h,h')+1)/theta.

The latter follows from the exact D_theta formula and
`exp(-x)(1+x)<=1` for x>=0. This gives a source channel with sender
factor `exp(-theta H)` and receiver-height cost
`C K_s^*[theta^(-1)+A Delta]`.

For its mass lower bound use the exact exponential product minimum

    a exp(-theta(h'-h))-1+theta(h'-h)>=log a.

The actual admissible lower bound h'>=0 only narrows this minimization.
With the same F=KJ, the full even stable lower bound
`L_k log F>=-C epsilon^(-sigma)` gives mass at least
`c K_s^* J(V_s) exp[-theta(H_s+A Delta)]`.
Taking `theta=(1+H_s+A Delta)^(-1)` recovers H5 up to constants.

Both variants preserve the common unweighted receiving law. They
still concern the natural micro-source and its actual source observer.
They do not assert that a far output is close to the physical source,
or that the conditional height bound persists after revealing a finer
full-phase observation. The normalized positive-age CBR current remains
unpaid. A proposed use of H5 or H17 must retain those observer and
calendar-time distinctions, together with all genuine exit terms.
