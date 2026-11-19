# Future-focus normalization: exact age control and the remaining boundary

Date: 2026-11-19 UTC. Author: /root/receiving.
Identifier: **FAN32**, version 1.
Status: geometric selection lemma and scoped normalization diagnostics.
No new sharp-native realization or original Holder theorem is claimed.

LRS32 now pays a constant stable continuation for every stable order.
The remaining same-position gate requires a sharp normalization with a
positive future source strip. This note tests a homogeneous way to
select the focus jointly with a pair. It controls the selected age,
but does not supply that positive strip or the required physical
anchor geometry.

## 1. A family of homogeneous focused denominators

Put \(k=1+\sigma\), fix \(N=8\), \(A\ge1\), and \(0<\alpha<1\).
Assume on the relevant same-time comparison region
\[
 |f(x,v)-f(x,w)|\le M|v-w|^\alpha,\qquad
 |f(x,v)-f(y,v)|\le CM|x-y|^{\alpha/k}.                \tag{FAN1}
\]
The intermediate points must lie in that region. Here \(M>0\) is
the actual velocity seminorm, or a bound attained arbitrarily
closely by velocity-only pairs. VSI supplies such a comparison
with a structural \(C\) in its stated interior scope, after the
original bounded/source terms are included.

For a pair difference \((\xi,\zeta)\) and a prospective age
\(\tau\ge0\), define
\[
 D_{A,\tau}(\xi,\zeta)
     =\bigl(|\zeta|^N+
                A^N|\xi+\tau\zeta|^{N/k}\bigr)^{1/N},
 \qquad a=\tau/D_{A,\tau}^{\sigma}.                  \tag{FAN2}
\]
Choose
\[
 \frac{\alpha}{k}<\beta<\frac{\alpha}{\sigma},
                 \qquad \beta<1,\qquad \varepsilon>0,
\]
and the denominator
\[
 F_{A,\varepsilon}(\xi,\zeta,\tau)
       =D_{A,\tau}^{\alpha}(1+a/\varepsilon)^\beta.   \tag{FAN3}
\]
All three variables have the kinetic scaling
\((\xi,\zeta,\tau)\mapsto(r^k\xi,r\zeta,r^\sigma\tau)\);
FAN3 scales by \(r^\alpha\).

Write \(p=|\zeta|/D\), \(q=A|\xi+\tau\zeta|^{1/k}/D\).
Then \(p^N+q^N=1\), and
\[
 |\xi|/D^k\le A^{-k}q^k+ap .
\]
Since \(\alpha/k<1\), FAN1 gives the exact upper interface
\[
 \frac{|f(x,v)-f(y,w)|}{F_{A,\varepsilon}}
 \le M\,
 \frac{p^\alpha+C A^{-\alpha}q^\alpha
                         +C a^{\alpha/k}p^{\alpha/k}}
                       {(1+a/\varepsilon)^\beta}
 \le M\,\frac{1+C A^{-\alpha}+C a^{\alpha/k}}
                       {(1+a/\varepsilon)^\beta}.    \tag{FAN4}
\]
The latter is bounded uniformly in \(a\ge0\), because
\(\beta>\alpha/k\). Thus the supremum of this quotient over
all allowed ages is finite under FAN1. It is at least \(M\):
take a velocity-only near-maximizing pair and \(\tau=0\).
This conclusion does not require a compactness assertion about
the maximizing pair.

## 2. Quantitative control of the selected normalized age

Suppose
\[
                  C A^{-\alpha}
                    +C\varepsilon^{\alpha/k}<2^\beta-1. \tag{FAN5}
\]
Every pair/age with quotient at least \(M\) in FAN4 then has
\[
                                  a<\varepsilon.    \tag{FAN6}
\]
To prove it, let \(r=\alpha/k<\beta<1\). For \(x\ge1\),
\[
       \frac{(1+x)^\beta-1}{x^r}\ge2^\beta-1.         \tag{FAN7}
\]
Indeed its derivative has the sign of
\(\beta x(1+x)^{\beta-1}-r[(1+x)^\beta-1]\), which is at least
\(\beta[1-(1+x)^{\beta-1}]\ge0\), since \(r\le\beta\).
If \(a=\varepsilon x\ge\varepsilon\), the hypothesis that the
quotient is at least \(M\) gives
\[
 (1+x)^\beta-1\le C A^{-\alpha}
                         +C\varepsilon^r x^r
       \le(C A^{-\alpha}+C\varepsilon^r)x^r,
\]
contradicting FAN5--7.

The condition can be met with fixed parameters at each fixed
\(\alpha\). For example choose \(\beta=\theta\alpha\), where
\(1/k<\theta<1/\sigma\), and take
\(A^{-\alpha}\) and \(\varepsilon^{\alpha/k}\) much smaller
than \(\alpha\). One may additionally require \(A^k\varepsilon\le1\).
This is an exact geometric age estimate. It does not say that
the age is bounded BELOW by a positive number.

## 3. What a single selected future focus would actually supply

Suppose a normalized pair has \(D=1\) and selected age \(a_0>0\),
and suppose one has already realized the exact sharp modulus
associated with the supremum of FAN3 at all subsequent physical
times. Keep the actual focus \(T_*=a_0\) fixed. For
\(0\le t\le a_0\), set \(\tau(t)=a_0-t\).

For a relative phase \((x,v)\) measured against a ballistic anchor,
the quantity
\[
          d(t,x,v)=D_{A,\tau(t)}(x,v)
\]
is unchanged by its relative free transport:
\((\partial_t+v\cdot\nabla_x)d=0\).
Consequently the exact normalized majorant would be
\[
 B(t,x,v)=
 \frac{d(t,x,v)^\alpha
       [1+\tau(t)/(\varepsilon d(t,x,v)^\sigma)]^\beta}
                     {(1+a_0/\varepsilon)^\beta},
\]
with material derivative
\[
 (\partial_t+v\cdot\nabla_x)B
            =-\frac{\beta B}{\varepsilon d^\sigma+\tau(t)}
            \le0 .                                  \tag{FAN8}
\]
An inner flattening can be made by replacing \(d\) in this formula
by a smooth nondecreasing majorant \(\psi(d)\), constant near zero
and equal to \(d\) near and above one. This still has the favorable
material sign and agrees with the own-anchor value at \(t=0,d=1\).
Because \(\alpha-\sigma\beta>0\), the unflattened radial function
is increasing, so this replacement remains a majorant.

On \(0\le\tau\le a_0\le\varepsilon\) and
\(A^k\varepsilon\le1\), the normalized velocity increment
direction is \((A^k\tau w,w)\), with bounded coefficients.
The flattened radial function has derivatives and full stable
receiving action of order \(O(\alpha)\), uniformly over
\(\tau/\varepsilon\in[0,1]\), for fixed structural flattening
and fixed \(\beta/\alpha\). Its growth is of order \(d^\alpha\);
the full tail is integrable when \(\alpha<\sigma\).
Thus the formal source geometry of a positive-age selected focus
would be favorable. The missing claims are the realization of
the exact common modulus and a usable positive age.

Two independent limitations remain:

1. FAN6 permits \(a_0=0\). For a nonconstant field depending only on
   velocity, the supremum in FAN3 can be attained or approached
   by a velocity-only pair with \(\tau=0\), and a positive age
   strictly increases its penalty. Small selected age is not a
   positive future strip.
2. Even if \(a_0>0\), focused closeness controls
   \(\xi+a_0\zeta\), not the physical \(\xi\). The physical gap
   can be approximately \(-a_0\zeta\). Then an actual experiment
   of length at most \(a_0\) need not have the narrow initial
   position cone required by SER/LRS.

No assertion that either issue is impossible to repair is made.

## 4. The exact coarse cutoff from a bounded-age supremum

A different normalization might take the supremum only over
\[
                        0\le \tau/D_{A,\tau}^\sigma\le H .
\]
After one focus \(T_*\) has been chosen, its later pair of
focused radius \(\rho\) at time \(t\le T_*\) belongs to that
normalization only when
\[
  T_*-t\le H\rho^\sigma,\qquad
       \rho\ge[(T_*-t)/H]^{1/\sigma}.                 \tag{FAN9}
\]
This is a truncated sharp modulus. At a base pair whose age is
the boundary value \(H\) and whose radius is one, the initial
cutoff in FAN9 is one. It gives no sharp comparison at slightly
smaller radii. A pair-dependent shear therefore cannot silently
be converted into one common future metric on all pairs.

If one proves the strict focal slack
\(a_0\le H\rho_0^\sigma\) for some fixed \(\rho_0<1\), FAN9
does control all radii at least \(\rho_0\) throughout the
remaining future strip. An independent small-radius original
range majorant would still have to be supplied before building
a global nonnegative original field. This is a possible precise
weaker interface; it is not proved here.

## 5. Shifting a zero-age maximizer has a real entrance debit

At a normalized same-position velocity pair \((\xi,\zeta)=(0,e)\),
\(|e|=1\), the zero-age denominator is exactly one. If it is
shifted to a small positive age \(h\), then
\[
 D(h)=[1+A^N h^{N/k}]^{1/N},
\]
\[
 F(h)=D(h)^\alpha
               [1+h/(\varepsilon D(h)^\sigma)]^\beta
       =1+\frac{\beta}{\varepsilon}h
                  +O_{\alpha,A,\varepsilon}(h^{\min(2,N/k)}).
                                                               \tag{FAN10}
\]
The expansion is at fixed \(\alpha,A,\varepsilon\); \(N/k>2\)
in the present choice \(N=8\), \(k<3\).
The native normalized entrance correction is therefore
\[
           [F(h)-1]/\alpha
                    =(\beta/\alpha)\,h/\varepsilon+o(h).
\]
Dividing by an actual record mass proportional to \(\eta h\)
leaves a cost proportional to \(1/(\eta\varepsilon)\).
The correction tends to zero in absolute terms, but not relative
to that cohort. This is a calibration of this particular repair,
not a native counterexample or a universal no-go statement.

## 6. A localized unsheared transport check

ASP32 bounds the spatial fraction of a sharp unsheared pair by
\[
 q^{N-\alpha}\le (NC/\alpha)A^{-\alpha},\qquad
          |\xi|=A^{-k}q^k
\]
at unit total radius. In an aligned configuration with velocity
separation bounded above and below, the material derivative of
the unsheared alpha-power barrier at that pair has size
\[
       \alpha A^N|\xi|^{N/k-1}
           \asymp \alpha A^k q^{N-k}.                \tag{FAN11}
\]
Thus simply localizing the global \(O(\alpha A^k)\) transport
bound near the initial sharp anchors does not automatically
make it structural. Inserting only the exponent supplied by
ASP gives an \(A\) power
\[
              k-\frac{\alpha(N-k)}{N-\alpha}>0
\]
for small \(\alpha\). This compares available certificates;
it is not a lower bound on every actual native contact's work.
A sign, a stronger actual pairing estimate, or a different
normalization would still be needed.

## 7. Exact continuation point

Sources read completely: ASP32,
root_anisotropic_sharp_pair_and_transport_cost.md,
1211c856d499960e5451894792acd9ef0f87d464; SER32 v1.1,
ac9c1cc7ec2967fccf3eeb8ec680136c2337a38f; LRS32,
83d0d9c242c1f88cb2d42d2ff8632b2f689086c8; VSI,
../../2026-11-03-evening/counter_velocity_to_spatial_holder.md,
4369b44379c4f9cd1d0c30fc3977f2fce97babfa.

The remaining executable normalization task is to obtain one
fixed future metric with a positive usable source strip AND
physical initial positions in the LRS narrow cone, without an
unpaid entrance correction. FAN6 supplies only an upper age bound.
FAN9 is the exact coarse comparison available from bounded
pair-dependent ages. The unrestricted target remains open.
