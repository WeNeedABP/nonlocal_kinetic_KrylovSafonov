# Signed velocity powers, scalar front occupation, and spacetime Fourier decay (SVP29)

Let \(0<\sigma<2\). On a true time interval of length at most one
consider
\[
 Y_t=Y_0+\int_0^t W_s ds,\qquad
 W_t=W_0+M_t+\int_0^t a_s ds.                                      \tag{1}
\]
The actual scalar jump semimartingale \(M\) has zero symmetric-
truncation drift, no continuous martingale part, and a predictable
even jump multiplier between \(\lambda_1,\Lambda_1>0\) relative to
\(|j|^{-1-\sigma}dj\,dt\). These hypotheses may be imposed up to a
true stop \(\zeta\le1\). The initial variables need no moment. Take
\(a=0\) for \(0<\sigma<1\); for \(1\le\sigma<2\) bounded adapted
acceleration \(|a|\le A<\infty\) is allowed.

There exists \(0<p<\min(1,\sigma)\) with
\(0<\beta=\sigma-p<1\) such that, uniformly for the laws in (1),
\[
 \begin{split}
 E\int_0^\zeta |W_t|^{-\beta}dt&\le C,\\
 E\int_0^\zeta 1_D(Y_t)dt&\le C\min(1,|D|^{\beta/(1+\sigma)})
                     \quad (D\subset\mathbb R\hbox{ Borel}),\\
 \left|E\int_0^\zeta e^{iN Y_t}dt\right|
               &\le C(1+|N|)^{-\beta/(1+\sigma)}.                 \tag{2}
 \end{split}
\]
The exponent for \(a=0\) may be taken with
\[
 \beta\ge
 \begin{cases}
 c_\sigma\lambda_1/\Lambda_1,&\sigma<1,\\
 c\sqrt{\lambda_1/\Lambda_1},&\sigma=1,\\
 \sigma-1+c_\sigma\lambda_1/\Lambda_1,&\sigma>1 .
 \end{cases}                                                       \tag{3}
\]
For \(\sigma>1\) the same exponent works for any fixed bounded
acceleration, changing the constant. At \(\sigma=1\) one may use a
sufficiently small constant times
\(\min(\sqrt{\lambda_1/\Lambda_1},\lambda_1/A)\) with the second
entry omitted if \(A=0\). These are fixed-tuple improvements. The
high-contrast sharpness of SCM29 for its *common* exponent is
unaffected; SCM29 also permits general finite-variation fronts at
\(\sigma>1\), rather than bounded acceleration alone.

For an actual multidimensional kinetic law apply (1) to
\(Y=e\cdot X-\int b_tdt\) using the original projected jump
characteristics and \(a=-b'\), or to a difference of two independent
true kinetic laws. The scalar initial velocity may include an
arbitrary constant shift. In particular, without any front and
for all \(\tau\in\mathbb R,\ |\xi|\ge1\),
\[
 \left|\int_0^1 e^{i\tau t} E e^{i\xi\cdot X_t}dt\right|
    +\int_0^1 |E e^{i\xi\cdot X_t}|^2dt
                       \le C |\xi|^{-\beta/(1+\sigma)}.              \tag{4}
\]
Use \(Y=(\xi/|\xi|)\cdot X+(\tau/|\xi|)t\) in the first term
and the same projection of the difference of independent copies in
the second. The constants are independent of the frequency and of
the possibly unbounded starting velocities. Bounded-variation
deterministic temporal weights are also allowed in the oscillatory
bound, with the supremum and variation of the weight paid below.
These are individual spatial Fourier frequencies, not a summed
projected Krylov estimate.

## 1. The two power generators of the actual row

Put \(P(x)=|x|^p\), \(S(x)=\operatorname{sgn}(x)|x|^p\).
At each \(x\ne0\), rescaling the paired integral gives uniformly
over the even rows
\[
                  L_q P(x)\ge c_p|x|^{-\beta},\qquad
                  |L_q S(x)|\le C_p|x|^{-\beta}.                    \tag{5}
\]
For the second bound just use the absolute paired second difference at
\(x=1\) or \(-1\): on \(|j|<1/2\) it is \(O(j^2)\), on the compact
middle annulus it is bounded, and the tail is integrable since
\(p<\sigma\).

For the first, set
\(D_p(z)=(1+z)^p+|1-z|^p-2\) for \(z>0\).
The minimal generator coefficient is exactly
\(\int_0^\infty(\lambda_1(D_p)_+-\Lambda_1(D_p)_-)
 z^{-1-\sigma}dz\).
For \(\sigma<1\) take \(p=\sigma-\delta\in[\sigma/2,\sigma)\).
The negative integral is bounded by \(C_\sigma\) using a quadratic
bound at zero; at large \(z\), \(D_p(z)\ge c_\sigma z^p\), so the
positive integral is at least \(c_\sigma/\delta\). Take
\(\delta=c'_\sigma\lambda_1/\Lambda_1\) small.

For \(\sigma\ge1\) use \(p=1-\delta\) close enough to one that
\(p>\max(0,\sigma-1)\). The negative integral is \(O_\sigma(\delta)\).
On \(z<1/2\) use the bound \(C\delta z^2\) from the second
derivative. Away from zero on a fixed compact interval,
\(D_1\ge0\) and \(|D_p-D_1|\le C\delta\), since
\(u^p|\log u|\) is locally bounded down to \(u=0\) for \(p\ge1/2\).
For all sufficiently large \(z\) the difference is already positive.
For \(\sigma>1\) the positive integral has a fixed lower bound on a
single outer annulus, so \(\delta=c'_\sigma\lambda_1/\Lambda_1\)
works. For \(\sigma=1\) its tail is at least \(c/\delta\). Thus
\(c_p\ge c\lambda_1/\delta-C\Lambda_1\delta\) at critical order.
Taking \(\delta\) a sufficiently small constant times the minimum
in the statement also gives \(c_p>2A p\) whenever \(A>0\).
This proves the choices (3).

Take a nonnegative even smooth mollifier \(\rho_\epsilon\) on
\([-\epsilon,\epsilon]\), and denote mollification by a subscript.
The frozen row in each instance of (5) is a translation-increment
operator. Convolution at fixed row therefore gives at every base
\[
 L_q P_\epsilon\ge c_p J_\epsilon,\qquad
 |L_q S_\epsilon|\le C_p J_\epsilon,\qquad
 J_\epsilon=\rho_\epsilon*|\cdot|^{-\beta}.                          \tag{6}
\]
For justification, the integral of the absolute paired difference
of either original power is bounded by \(C|x|^{-\beta}\) at
\(x\ne0\), which is locally integrable since \(\beta<1\); Fubini
applies after convolution. No spatial constancy of the actual
predictable row across distinct sending states is used.

Both mollified first derivatives are bounded in modulus by
\(p\,\rho_\epsilon*|\cdot|^{p-1}\). For \(\sigma>1\) use
\(1-p<\beta\) to bound
\(A p |x|^{p-1}\le(c_p/2)|x|^{-\beta}+C(A,c_p)\) and convolve.
For \(\sigma=1\) the powers agree and the preceding choice makes
the drift absorbable. It follows that the drifted generator on
\(P_\epsilon\) is at least \(c'J_\epsilon-C\); the absolute
drifted generator on \(S_\epsilon\) is at most \(C(J_\epsilon+1)\).

The original maximal tail for \(M\) is at most
\(\min(1,Ct u^{-\sigma})\) at displacement \(u\); this comes from
outer jump counting and the compensated inner squared maximal
estimate. Therefore \(E\sup_{s\le\zeta}|W_s-W_0|^p\le C\), also
in the presence of the bounded drift. Both powers, including their
mollifications, have a uniform global \(p\)-Hölder seminorm.
Dynkin's formula for \(P_\epsilon\) now gives
\[
                         E\int_0^\zeta J_\epsilon(W_t)dt\le C.       \tag{7}
\]
One can first localize: small jumps have bounded derivative for
each fixed \(\epsilon\), large-jump increments cost \(C|j|^p\)
and are integrable, and the expected supremum of the transformed
increments is finite. Initial powers cancel before taking
expectations. Fatou gives the first bound of (2). In particular
the occupation of \(\{|W|\le u\}\) is at most \(Cu^\beta\).

## 2. A quasimartingale upcrossing estimate at the signed power scale

The process \(S_\epsilon(W)\) is a martingale plus a finite-variation
part of uniformly bounded expected variation, by (6)–(7).
Its expected oscillation is also uniformly bounded by the original
increment \(p\)-moment. The martingale increment from time zero
has integrable maximal absolute value by these two bounds.
For a velocity threshold \(0<u\le1\) take \(\epsilon\ll u\).
The increasing transform separates \(W\le u/4\) and \(W\ge3u/4\)
by an interval of length at least \(c_pu^p\), because
\(\|S_\epsilon-S\|_\infty\le C_p\epsilon^p\).
The usual predictable buy-low/sell-high strategy on successive such
upcrossings has expected gain bounded above by the expected variation
of the drift. An unfinished trade loses at most the total path
oscillation of \(S_\epsilon(W)\), also bounded in expectation without
an initial moment. Truncate the number of trades before taking
expectations. Hence the expected number of upcrossings is at most
\(C u^{-p}\). Reflection gives the same negative-speed bound.

As in SCM29 §1, cover \(W\ge u\) by its positive hysteresis intervals,
from the first entry above \(3u/4\) until the next fall below
\(u/4\), and similarly for \(W\le-u\). Using open interior
thresholds if needed, both covers have expected total interval
count at most \(C(1+u^{-p})\). On a positive interval \(Y\) is
increasing, so \(\int 1_D(Y_t)W_tdt\le|D|\), and similarly with
\(-W_t\) on a negative interval. These are genuine pathwise
one-dimensional changes of variable. The fast-speed occupation
cost is consequently at most \(C|D|(u^{-1}+u^{-1-p})\).
Adding the slow bound and taking \(u=|D|^{1/(1+\sigma)}\) for
\(|D|\le1\) proves the second assertion in (2), including null sets
by a limit.

The same proof for a smooth \(0\le f(t,y)\le1\) with spatial
primitive \(P_f(t,y)=\int_{-\infty}^y f(t,s)ds\) gives
\[
 E\int_0^\zeta f(t,Y_t)dt\le
  C\{\|P_f\|_\infty^{\beta/(1+\sigma)}
       +(E\int_0^\zeta|\partial_tP_f(t,Y_t)|dt)^{\beta/(1+\beta)}\}
\]
for primitive size and derivative cost at most one. On each monotone
interval integrate the actual chain rule for \(P_f(t,Y_t)\);
the signed primitive's temporal cost enters divided by \(u\) and
the interval endpoint cost divided by \(u^{1+p}\).
Take the larger of the two separately balancing choices of \(u\).
This does not assume a bound on the primitive cost of an arbitrary
native spatial decoder.

## 3. A direct oscillatory test using the entire physical jump row

Let \(G_u(w)=w/(u^2+w^2)\). The scaled profile \(g(z)=z/(1+z^2)\)
has \(|L_qg(z)|\le C(1+|z|)^{-\beta}\) uniformly over frozen rows.
On a compact use smoothness. At \(R=|z|\ge2\), the paired inner
integral on \(|j|\le R/2\) is \(O(R^{-1-\sigma})\) by the second
derivative, and the bounded profile gives \(O(R^{-\sigma})\) for
the outer part. Since \(\beta<\sigma\), the claim follows. Scaling,
and differentiating the profile for the acceleration term, give
\[
 |L_qG_u(w)|\le C u^{-1-p}(u+|w|)^{-\beta},\qquad
 |G'_u(w)|\le C u^{-2+\beta}(u+|w|)^{-\beta}.
\]
In the acceleration cases \(\sigma\ge1\) and \(u\le1\), so
\(u^{-2+\beta}\le u^{-1-p}\).
Also \(1-wG_u(w)\le C u^\beta(u+|w|)^{-\beta}\).

Apply the stopped jump formula to
\(e^{iNY_t}G_u(W_t)/(iN)\). The kinetic transport supplies exactly
\(e^{iNY_t}W_tG_u(W_t)\); the test endpoints cost \(C/(|N|u)\).
Estimates above and the first bound of (2) control the remaining
jump and acceleration integrals by \(C|N|^{-1}u^{-1-p}\),
and replacing \(W G_u\) by one costs \(Cu^\beta\).
Take \(u=|N|^{-1/(1+\sigma)}\) for \(|N|\ge1\). This proves (2).
A deterministic temporal weight of bounded variation contributes
its variation times \(C/(|N|u)\) and multiplies the existing
bounds by its supremum. For two independent phase trajectories
the scalar difference jump compensators add in the joint filtration;
there are no simultaneous jumps and the symmetric drift is preserved.
This proves (4), with the projected tuple in (3).

For unrestricted spacetime sets the primitive time cost is uncontrolled,
and (4) gives no spatial-frequency shell summation. These are concrete
remaining interfaces to the original full Hölder problem.
