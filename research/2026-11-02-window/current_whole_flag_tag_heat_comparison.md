# The common flag controls the incremental heat loss of the whole-source pair

Date: 2026-11-02. Author: /root/signed_current.
Status: new algebraic comparison and actual tag balance; independent audit
requested. The comparison is source-specific through WSA's exact same-flag
formula. It is not the false generic observed heat-loss contraction excluded
by OBL, and it does not assign a sign to an indefinite Student shear.

## WTC1. Three positive populations and their two ratios

Let m,n,w be positive populations, after any common observation, with

    0<=n<=K m,       0<=w<=m.

Write r=n/m and q=w/m. For 0<=eta<=1 and c,d>=0 put

    mD=m+d w,       nD=eta n+c w.

The psi entropy F(m,n)=integral m psi(n/m), with
psi(r)=(1+r)log(1+r)-r, has directional relative Fisher density

    j0=m |grad r|^2/(1+r).

The corresponding density for the new pair is EXACTLY

 jD=m |eta grad r+A(r,q)grad q|^2
                         /[1+eta r+(c+d)q],
 A(r,q)=(c-d eta r)/(1+d q).                         (WTC1)

This follows by differentiating rD=(eta r+cq)/(1+dq), including its
old-denominator derivative. The formula holds for any scalar direction
or positive semidefinite quadratic form on gradients.

Use the flag relative entropy

 H(m,w)=integral m phi(q),
 phi(q)=q log q-q+1,
 i_tag=m |grad q|^2/q.                              (WTC2)

Values at q=0 are interpreted by lower semicontinuity. In the actual
finite-A construction w is strictly positive relative to the unweighted
old population, so common positive observations cause no version issue.

## WTC2. An explicit upper bound for the heat correction

Set B(r,q)=1-eta+(c+d)q. Weighted Cauchy--Schwarz, using

 1+eta r+(c+d)q=eta(1+r)+B(r,q),

gives

    jD-eta j0 <= m A(r,q)^2 |grad q|^2/B(r,q).       (WTC3)

Hence a sufficient uniform comparison coefficient is

 C_tag=sup_(0<=r<=K,0<=q<=1)
            q(c-d eta r)^2/[(1+dq)^2 B(r,q)].       (WTC4)

Removable zero denominators are assigned their limiting values. In
particular, whenever the indicated denominators are positive,

 C_tag<=(c+d eta K)^2/(c+d),
 C_tag<=(c+d eta K)^2/(1-eta).                       (WTC5)

Now take WSA's WHOLE exponential source:

 K=1/h, eta=exp(-l/h), d=1-exp(-a l),
 c=c_h(l)=a integral_0^l h^(-1)exp(-(l-u)/h)exp(-a u)du.

Its exact coefficients satisfy

 c<=a(1-eta),
 d eta/h<=a(l/h)exp(-l/h)<=a(1-eta).

Consequently WTC5 proves the particularly simple bound

    jD-eta j0 <=4a^2(1-eta) i_tag.                  (WTC6)

The old-denominator change has been included. No inverse Gram estimate,
spatial derivative bound, entropy cap logarithm, or heat-loss contraction
under an earlier observation has been used.

## WTC3. The inequality holds for every common observation channel

The Fisher calculation is the full homogeneous Hessian calculation in
the three variables (m,n,w): after the radial direction is removed,
an arbitrary variation is represented by the two ratio variations
dr,dq. Thus WTC3--4 say that

 G(m,n,w)=F_density(m+dw,eta n+cw)
             -eta F_density(m,n)-C_tag H_density(m,w)

is concave on the convex cone 0<=n<=K m, 0<=w<=m. First prove this
on its positive interior, then pass to the boundary by the continuous
convex-entropy extensions. The functional is homogeneous of degree one.

Let T be ANY common positive mass-preserving observation channel. The
cone is preserved, and the homogeneous Jensen inequality for concave G
gives integral G(Tm,Tn,Tw)>=integral G(m,n,w). Equivalently, writing
L_T for the entropy loss of the indicated functional,

 L_T F(m+dw,eta n+cw)-eta L_T F(m,n)
                         <=C_tag L_T H(m,w).        (WTC7)

In particular, the whole-source coefficient in WTC6 is legitimate in
WTC7. This compares the TWO losses on the left through an additional
specific tag entropy. It does not compare the heat loss before and
after an unrelated preliminary observation, which OBL disproves.

For a common Gaussian heat step WTC7 also follows directly by
integrating WTC6 along the heat path; all ratio caps persist. Averaging
its actual tilted or vertical heat steps against the retained clock
therefore yields

    LtD-eta Lt0 <=4a^2(1-eta) Lt_tag.                (WTC8)

Only the upper sign is asserted. The analogous bound holds for the
vertical loss. A separate rational-v score estimate pays a required
opposite sign there.

## WTC4. The whole flag tag has bounded entropy and a paid source term

For the actual populations let P=E[delta_Z], w=E[W delta_Z] and
m=E[(2-W)delta_Z]. Keep the same common observation. With
barW=E[W|observation],

    q=barW/(2-barW),       0<q<=1.

Since 0<=phi(q)<=1 on [0,1],

    0<=H(m,w)<=mass(m)<=2.                          (WTC9)

The actual whole receiving source is S_all. The equations of w and m
have source contributions -S_all and +S_all, respectively. This can
be checked at an A event: relative to the predictable state jump,
W loses b=W_-/2 at the true poststate, while G gains the same b there.
Their entropy source contribution is exactly

 B_tag=integral S_all[(1-q)-log q]>=0.                (WTC10)

It is paid uniformly after the fixed velocity observation. Indeed
S_all<=C_R m, and Jensen gives

 -log q<=log 2+E[-log W|observation]
             =log 2+(log 2)E[N_A|observation].

Using m<=2P and E N_A(s)=lambda_A s,

 integral m(-log q)<=2 log 2 [1+lambda_A s].          (WTC11)

The same bound holds after the independent future clock average; no
uniform pointwise lower bound on q is being claimed. Thus B_tag has
a finite C_(R,T) spacetime budget.

The predictable even-row state terms are also paid at C_(R,T).
Their tests are log q and 1-q. The rational observation bounds the
v derivatives of log w and log m, hence those of log q; it bounds the
first two v derivatives of q by C_R q<=C_R. Even row pairing and the
inherited finite moderated second mark moment prove the stated state
budget. The actual A-source contribution remains WTC10, not an
unrecorded state correction.

## WTC5. Exact tag current and the lag-face payment

Under the same positive-base finite-clock chronology as PWT,

 d_s H(s,s+l)=P_tag,Student+C_tag,state+Lv_tag-Lt_tag+B_tag.

The Gaussian-response identity is exact for this physical tag pair.
Therefore its COMPLETE physical current is

 P_tag,physical=d_s H-C_tag,state-B_tag.             (WTC12)

Both entropy endpoints are bounded by WTC9, and the other terms were
paid above. Hence

    |integral P_tag,physical(s,s+l)ds|<=C_(R,T),     (WTC13)

uniformly in positive spatial base scale and admissible lag. This is
the signed time integral; it is not total variation of the current.

At FIXED physical s the populations w,m do not depend on terminal t,
so their exact terminal derivative is

    partial_l H(s,s+l)=-Lt_tag(s,s+l).               (WTC14)

Let a normalized nonnegative lag weight be supported in [ell,2ell]
and bounded by C/ell. From WTC8--9 and WTC14,

 integral_l weight(l)[LtD-eta(l)Lt0]dl
       <=C_a min(1/h,1/ell)
                   [H(s,s+ell)-H(s,s+2ell)]
       <=C_a min(1/h,1/ell).                       (WTC15)

After physical-time integration this pays the adverse terminal heat
correction with no inverse Gram estimate, no loss of the old flag,
and both genuine lag faces retained. Finite bands suffice for this
bound; their monotone/exact entropy passage uses the inherited
chronology rather than an inverse estimate on an empty band.

For the product observation of a fixed rational velocity kernel
followed by spatial Gaussian and future Gaussian noise, the last
bracket also tends to zero after time integration as S,ell tend to
zero. To justify this, each further observation contracts H from the
fixed rational-only input; its upper bound is that input entropy.
The averaged pairs converge weakly back to the same input, so lower
semicontinuity plus Jensen after forgetting the clock gives the
matching lower bound. Thus the averaged H values converge to the
same rational-only entropy. In this observation family WTC15 is
o(1/h) at FIXED h on a vanishing lag strip. This assertion does not
automatically apply to the full-phase Student with a shared hidden
temperature, where FSC4 establishes only the required liminf.

## WTC6. What is still missing

The tag's bounded signed FULL physical current in WTC13 does not
bound its individual Student current or its tilted heat loss at an
individual lag. WTC14--15 supply the needed lag-face estimate instead.

More fundamentally, WTC7 is an inequality for positive observation
losses. The Student covariance shear is an indefinite covariance
direction. The negative semidefinite Hessian of G does not give a
sign after contraction with that indefinite direction. Even with
q spatially constant, so the tag Fisher and tag current vanish, the
remaining coefficient of the r-gradient square in WTC3 can be
strictly negative; its contraction with a mixed x/v tensor can
have either sign. No bound for the individual fine shear follows
from WTC6 by replacing a positive quadratic form with that tensor.

Consequently WSA18's heat difference is now paid by a specific
same-flag entropy with known actual chronology. Its fine physical
current term and the coefficient-one relation WSA22 remain. This
note records the exact useful cancellation and its precise limit,
rather than treating source regularity as a solution of the target.
