# A scored Gaussian comparison for the compensated live squared loss

Date: 2026-11-17 UTC. Author: `/root`.
Identifier: **SGS28**, version 1.
Status: exact scalar finite-mark lemma; independent audit requested.
Its quadratic-variation debt is explicit and is NOT yet paid by a native
clock-compatible functional. No target resolution is asserted.

The extra quadratic compensation may depend on the independent Gaussian
score. Its expectation is uniformly bounded, so this dependence does not
create a covariance-width factor in the final native bracket debt. This
avoids the false branchwise absorption by sender A_W alone.

## 1. A scalar minimization valid for every real receiving label

Fix a closed interval J of any finite positive length and delta>0. Put

    l(f)=dist(f,J)^2/delta^2.

At a sender outside J, let u=dist(f,J)>0 and e be its outward sign.
Then l'(f)=2 e u/delta^2, and for EVERY real D,

    l(f+D)>=l(f) (1+e D/u)_+^2.                       (SGS1)

The opposite side of J can only increase the left side. For q>0,
r>=0 and A>0, direct minimization over d=e D/u gives

    q r (1+d)_+^2-q-2q d+A d^2
       >=F(q,A,r):=q(A+q)(r-1)/(A+q r).               (SGS2)

Indeed the minimizer of the quadratic branch is
`d=q(1-r)/(A+qr)>-1`; the other branch has its constrained minimum
at -1 and cannot be smaller. Thus SGS2 also covers r=0. At a sender
inside J, l=l'=0 and the desired lower bounds are immediate from
nonnegativity of the receiving loss and the quadratic compensation.

## 2. Pair two actual even marks against a Gaussian

Let g be the Gaussian value at the actual sender/output separation.
For one physical displacement h define

    b=h^T Gamma^(-1)h,
    xi=h^T Gamma^(-1)(y-z),
    r_+=exp(-b/2+xi),  r_-=exp(-b/2-xi).

The two Gaussian receiving values are g r_+ and g r_-. Let the actual
increment-even coefficient have the SAME value q in [lambda,Lambda]
on both marks, and retain arbitrary actual label increments D_+,D_-.
For b<=1 set

    A=100 Lambda(1+xi^2).

Then

    (1/2)sum_(sign=+,-) {
       q[g r_sign l(f+D_sign)-g l(f)-g l'(f)D_sign]
                 +A g D_sign^2/delta^2 }
       >= (lambda/4) l(f) partial_hh g
                                      -Lambda b g l(f). (SGS3)

The scalar loss and its interval are held at this current output while
pairing the marks. They need not be the same at another output. There
is no assumption about a receiving posterior or a relation between
D_+ and D_- beyond their being the two true label increments.

### Proof of the uniform Gaussian bound

Write x=xi^2 and t=q/A. Then t<=1/100 and tx<=1/100. Applying SGS2
to each mark, their mean divided by q is

    (1+t) N/D0,
    N=(1-t)exp(-b/2)cosh(xi)-1+t exp(-b),
    D0=1+2t exp(-b/2)cosh(xi)+t^2 exp(-b).

Put Cxi=cosh(xi)-1>=x/2. Since 0<=b<=1,

    N>=(1-t)exp(-1/2) Cxi-(1+t)b/2,
    1<=D0<=(1+t)^2+2t Cxi.

The function `v/[(1+t)^2+2tv]` is increasing for v>=0, hence

    Cxi/D0 >= x/[2((1+t)^2+t x)] >= x/2.0602.

It follows that the paired minimum is at least

    q[(1-t^2)exp(-1/2)x/2.0602-(1+t)^2 b/2]
       >=q[x/4-b].

Use q>=lambda on x and q<=Lambda on b. Because
`partial_hh g/g=x-b`, this is at least the right side of SGS3.
Every inequality retains the sign of the actual Gaussian Hessian.

## 3. Complete stable tail and integrated score cost

For b>1 instead set A=100 Lambda. SGS2 gives for every r>=0

    F(q,A,r)>=-q(1+q/A)>=-1.01 Lambda.

Thus the corresponding complete paired current is at least
`-2 Lambda g l(f)`, with the declared quadratic compensation. No
large receiving gain or original mark has been removed.

The added score-weighted quadratic term has a simple EXACT control
after integration in output y. At a fixed sender and fixed mark,
D_sign is determined by the actual label field and mark, independently
of the added Gaussian. Moreover

    int g(y-z) xi^2 dy=b.

Therefore on b<=1,

    int A g D_sign^2/delta^2 dy
                      <=200 Lambda D_sign^2/delta^2.

On b>1 its bound is 100 Lambda instead. Integrating all marks gives a
debt at most

    (200 Lambda/delta^2) E int int (Delta_w W)^2 nu(dw)dt,

or `(200 Lambda/lambda)/delta^2` times the bracket with the actual q.
There is NO Gaussian leverage factor in this debt. This statement
does not say the debt is small for the native field at the required
delta: the ordinary O(alpha) bracket would give O(alpha/delta^2),
which is insufficient.

## 4. Optimized squared interval risk and the actual unpaid terms

One may apply SGS3 at any current active interval of

    B_2(mu_y)=inf_a int dist(f,[a,a+1-delta])^2/delta^2 dmu_y.

At p=1 its population first variation is exactly the active squared
loss. The physical and covariance derivatives use that same actual
active loss in the finite positive-floor/envelope approximation.
After integrating the small-mark ellipsoid, SGS3 supplies a covariance
derivative coefficient lambda/2, plus a fixed structural stable clock
and the explicit native quadratic debt above.

The actual semimartingale drift `l'(W)b_W` is separate and must also
be retained. Its pairing is not contained in SGS2's compensation.
The native folded-row hinge drift, a supported positive quadratic
potential, or a jointly retained convex birth may help pay these
terms, but none is asserted here. In particular, merely knowing the
mean native bracket is O(alpha) does not pay its delta^-2 coefficient.

The potential interval optimizer does not invalidate SGS3: it is
held at the current output before the pointwise mark inequality and
then is integrated as the actual population first variation. A full
nonsmooth current still uses its declared envelope approximation and
does not discard a changing-optimizer contribution by assertion.

The purpose of this lemma is the exact scored compensation and its
width-independent integrated cost. Closing the native corrected
current, including its clock and all faces, remains a separate task.

Sources: PKC28 v2 `1a2f08e4b985937f2b112bac7dd6f3323ccc9841` for the
Gaussian kinetic covariance convention; RHI28 v1
`7b8cb6108da54d0dbe763823c233e2c02f381f58` for the actual live-label
source convention. SGS1--3 and the rational scalar minimization are
derived explicitly above.

Fixed authorized window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
