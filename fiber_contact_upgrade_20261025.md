# A quantitative fiber estimate at a bounded-transport contact

Version FCU1, 2026-10-25. **Written auxiliary lemma, self-checked only.**
This is a contact estimate, not a uniform fiber-oscillation theorem. Its
purpose is to identify the norm and sign needed to use an averaged
velocity deficit in the stopped calibrated-path argument.

## FCU1 — Statement in fixed interior geometry

Fix a compact comparison set of base points inside Q and r_0>0 so
that every velocity ball B_(r_0)(v) used below lies strictly inside the
classical velocity domain. Let f solve the target equation in the
explicit local C1(t,x)/C2(v) classical domain. Put

    M=||f||_(L-infinity(D)),  H=||h||_(L-infinity(Q)).

Both norms can be essential. Let P(v) be C2 on the comparison
velocity neighborhood, with fixed bounds on its first two derivatives.
Suppose f-phi(t,x)-aP(v), a>=0, has a local upper contact at z_*,
interior in t,x, and at its time-position fiber the contact comparison
holds for all |v'-v_*|<r_0. Write

\[
 b=(\partial_t+v_*\cdot\nabla_x)\phi(t_*,x_*).
\]

Let g_* be any real number such that

\[
 \int_{B_{r_0}(v_*)}|f(t_*,x_*,v')-g_*|\,dv'\le\varepsilon.
                                                               \tag{FCU1.1}
\]

Then, with delta=(f(z_*)-g_*)_+,

\[
 \delta\le C a+C\varepsilon
   +C\varepsilon^{\sigma/(d+\sigma)}
       (M+H+a+|b|)^{d/(d+\sigma)}.                \tag{FCU1.2}
\]

C depends only on the structural parameters, fixed contact geometry
and the fixed derivative bounds for P. The displayed dimensional
form uses a fixed normalized r_0; its powers can be restored by
rescaling the velocity integral. A lower contact gives the identical
bound with delta=(g_*-f(z_*))_+.

If epsilon=0, the statement follows directly from continuity of f on
the velocity ball. Thus assume epsilon>0 below.

## FCU2 — Nonlinear maximum-principle proof

At the upper contact, write p=a grad P(v_*). Taylor's theorem gives

\[
 f(v_*+w)-f(v_*)-p\cdot w\le C_P a|w|^2,
 \qquad |w|<r_0.                                 \tag{FCU2.1}
\]

Time-position arguments are fixed in this calculation. If delta<=C a
or delta<=C epsilon, the claimed bound is already true. Otherwise,
choose the constants in these two tests sufficiently large, and set

\[
 r=(A_d\varepsilon/\delta)^{1/d}<r_0/4,
\]

where A_d is a fixed large dimensional constant. By Markov's
inequality, the set of receiving velocities for which
f(v')>g_*+delta/2 has measure at most 2epsilon/delta. Thus at least
half of the annulus r<|w|<2r consists of good receiving increments,
where

\[
 f(v_*+w)-f(v_*)\le-\delta/2.
\]

The case delta>C a, with C enlarged according to r_0 and grad P,
ensures |p dot w|<=delta/4 throughout this annulus. Hence on its
good part

\[
 f(v_*+w)-f(v_*)-p\cdot w\le-\delta/4.           \tag{FCU2.2}
\]

For any even admissible coefficient, the linear term integrates to
zero on every symmetrically truncated ball. Combining FCU2.1 with
FCU2.2, using the upper bound for the positive part and the lower
bound on the good set, gives

\[
 L_{k,|w|<r_0}f
 \le C\Lambda a r_0^{2-\sigma}
      -c\lambda\delta r^{-\sigma}
 =C a-c\delta^{1+\sigma/d}\varepsilon^{-\sigma/d}.
                                                               \tag{FCU2.3}
\]

The good set has measure at least a fixed multiple of r^d, and the
stable weight there is at least (2r)^(-d-sigma), which proves the
negative term. This argument applies to every even coefficient, so
the same bound applies to the truncated upper extremal operator.
In particular the proof has not paired a favorable receiving point
with an unjustified favorable mirror point.

The tail outside r_0 is bounded above by C M. At an ordinary
pointwise source representative, the equation and the contact give

\[
 b-H\le L_k f
 \le C(M+a)-c\delta^{1+\sigma/d}\varepsilon^{-\sigma/d}.
                                                               \tag{FCU2.4}
\]

Rearranging proves FCU1.2 in the remaining case.

Here is the essential-norm repair. On a slightly smaller fixed
interior neighborhood, the truncated upper extremal of f is
continuous: compact-continuous velocity Hessians dominate the
singularity and compact annular continuity handles the rest.
The transport derivative is continuous there. The equation, the
essential h bound and the constant tail bound give

    Tf <= M^+_(|w|<r_0) f +C M+H

almost everywhere. This continuous inequality extends to the
contact point. Applying FCU2.3 at that point yields the same
conclusion, without continuity of the exterior velocity values or a
pointwise essential-bound representative for h. The local receiving
values themselves have the pointwise M bound by continuity. For
lower contacts apply the upper argument to -f, replacing g_* by
-g_* and P by -P.

## FCU3 — Application and the precise missing interface

For a near-maximum argument put w=1-f>=0. At a suitable upper
contact of w, choose reference g_*=0 and

\[
 D(t,x)=\int_{B_{r_0}(v_*)}(1-f(t,x,v'))\,dv'.
\]

If the contact's transport derivative is bounded and D is small at
that contact, FCU1 gives a power bound on the pointwise deficit w.
The exponent sigma/(d+sigma) is consistent with the scaling of a
velocity bump of height eta^sigma and width eta: its velocity L1
size is eta^(sigma+d), while its fractional source is bounded.

The stopped high-value envelope argument supplies an integral of
D(t,X_t) along a path. It does **not** by itself give a small D at a
later upper contact of w with bounded transport derivative. In
particular, an isolated crossing time of two calibrated paths has
zero time measure. FCU1 does not permit substituting a path-integral
budget for its contact-fiber hypothesis. A trace, first-exit, or
contact-selection lemma accomplishing that substitution remains
unproved.

Likewise, FCU1 is not a uniform L1-to-Linfinity theorem for arbitrary
velocity slices: the bounded-transport contact requirement is
material. Keeping that requirement visible prevents silently
assuming the full kinetic regularity estimate.
