# Quantitative density cost of the OEG constant core

Date: 2026-11-05. Author: /root/kjn_audit.
Status: quantitative reconstruction of an existing actual-law ingredient;
complete auxiliary candidate, independent audit requested.

Source: [OEG4](../../2026-11-04-window/regularization_upper_core_ordered_envelopes.md),
blob 071c35ad2341df54ff0f8a12f5eabbf892149953.
OEG already proves phase absolute continuity for each fixed core radius.
The calculation below makes its radius dependence explicit. It neither
changes the constructed laws nor proves uniform overlap as the radius
vanishes.

## 1. Exact class and result

Let \(0<r\le1\), \(0<\sigma<2\), and \(d\ge1\).
Use the literal OEG construction: an additive velocity Lévy driver with
measure
\[
                a_0\,1_{\{|w|\le r\}}|w|^{-d-\sigma}\,dw,
\]
where \(a_0\) lies in a fixed positive interval, together with an
independent potential Poisson clock of measure
\[
                u\,1_{\{|w|>r\}}|w|^{-d-\sigma}\,dw\,dt .
\]
Potential outer proposals are accepted by any Borel rule depending on
the actual past and proposed mark. Between all jumps \(X'=V\).
The initial phase law may be arbitrary. This includes the high and low
OEG laws, with \(a_0=u\), and the stated constant-core variants.

Put
\[
                   Q=d(1+2/\sigma),\qquad
                   q_p=Q(1-1/p).
\]
If \(1<p<\infty\) and \(q_p<1\), the actual phase law has a density
\(\mu_t^r\) satisfying
\[
              \|\mu_t^r\|_p
                 \le C_p(t\wedge r^\sigma)^{-q_p},
                    \qquad 0<t\le1.
 \tag{UC1}
\]
The constant is uniform in the initial law and every outer acceptance
rule. In particular, if \(1<p<1+1/Q\), then
\[
          \int_0^1\|\mu_t^r\|_p^pdt
                     \le C_p r^{-\sigma Q(p-1)}
                     =C_p r^{-d(\sigma+2)(p-1)} .
 \tag{UC2}
\]
No exponential in \(r^{-\sigma}\) is needed for this upper density
bound. A communication lower bound is a separate issue.

## 2. The additive core kernel at all positive ages

Write \(p_a^r\) for the kinetic transition density of the additive
inner driver over age \(a\). Its velocity exponent is
\[
 \psi_r(\eta)
   =a_0\int_{|w|\le r}(1-\cos(\eta\cdot w))
                                      |w|^{-d-\sigma}\,dw .
\]
Subtracting the omitted stable tail gives
\[
                 \psi_r(\eta)\ge c|\eta|^\sigma-Cr^{-\sigma}.
\]
The kinetic characteristic function therefore has modulus at most
\[
 \exp\left\{-c\int_0^a|\eta+s\xi|^\sigma ds
                         +Ca r^{-\sigma}\right\}.
\]
For \(a\le r^\sigma\), Fourier integration and the exact kinetic
dilation give
\[
                         \|p_a^r\|_\infty\le C a^{-Q}.
 \tag{UC3}
\]
To check integrability, after scaling to unit age the continuous
homogeneous function
\(\int_0^1|\eta+s\xi|^\sigma ds\) is strictly positive away from
\((\xi,\eta)=0\), and is bounded below by a positive multiple of
\(|\eta|^\sigma+|\xi|^\sigma\). Its exponential is integrable.
The factor \(\exp(Ca/r^\sigma)\) is bounded on this short-age range.

For \(a\ge r^\sigma\), use the final inner interval of length
\(r^\sigma\). Its independent increment law is convolved with a
probability measure obtained from the preceding phase law by a
determinant-one kinetic shear. Thus
\[
                        \|p_a^r\|_\infty
                             \le\|p_{r^\sigma}^r\|_\infty
                             \le C r^{-\sigma Q}.
 \tag{UC4}
\]
This step avoids extending the exponential Fourier bound to long ages.
The same argument applies from every initial phase point.

Since each kernel has mass one, UC3–UC4 imply
\[
                      \|p_a^r\|_p
                           \le C_p(a\wedge r^\sigma)^{-q_p}.
 \tag{UC5}
\]

## 3. The last potential proposal gives an upper mixture bound

The rate of the independent potential outer clock is
\[
                    \lambda_r=c_{d,\sigma}u r^{-\sigma}.
\]
At a fixed terminal time \(t>0\), the age \(a\) since its last potential
proposal has density \(\lambda_r e^{-\lambda_r a}\) on \(0<a<t\)
and an atom \(e^{-\lambda_rt}\) at \(a=t\), corresponding to no proposal.

Conditional on that last proposal time and its complete incoming and
postproposal history, the subsequent interval has only the additive
inner driver. Its increments are independent of the history and of
the event that there are no future potential proposals. This uses
the actual independent clocks of the OEG construction. No analogous
conditioning claim is made for an arbitrary variable inner driver.

The postproposal starting phase distribution may depend on its age,
and the proposal may have been rejected. Both cases are harmless:
a mixture of translates of the same inner kernel has no larger
\(L^p\) norm. Minkowski therefore gives
\[
 \|\mu_t^r\|_p
 \le e^{-\lambda_rt}\|p_t^r\|_p
       +\int_0^t\lambda_r e^{-\lambda_ra}\|p_a^r\|_p\,da.
 \tag{UC6}
\]

If \(t\ge r^\sigma\), substitute \(a=r^\sigma b\) in the integral
and use \(q_p<1\):
\[
 \int_0^t\lambda_r e^{-\lambda_ra}
               (a\wedge r^\sigma)^{-q_p}da
 \le C_p r^{-\sigma q_p}
       \int_0^\infty e^{-c b}(b\wedge1)^{-q_p}db
 \le C_p' r^{-\sigma q_p}.
\]
The no-proposal atom obeys the same bound. If \(t<r^\sigma\),
the integral is at most
\[
                 C_p r^{-\sigma}t^{1-q_p}
                              \le C_p t^{-q_p},
\]
and the atom is at most \(C_p t^{-q_p}\).
This proves UC1. Raising it to the \(p\)-th power and integrating in
\(t\) proves UC2 when \(Q(p-1)<1\).

This is a density upper bound obtained from potential proposals.
It does not assign a uniform lower mass to a long proposal-free event.

## 4. What this supplies to the fractional telescope criterion

For \(1<p<\min(2,1+1/Q)\), convolution decreases the \(L^p\) norm.
Applying KCR4 to each actual \(\mu_t^r\) and summing its geometric
weights gives
\[
 \int_0^1{\mathfrak F}_p(\mu_t^r;H)\,dt
 \le C_{p,\sigma}H^{(1-1/p)/\sigma}
                 r^{-d(\sigma+2)(p-1)} .
 \tag{UC7}
\]
Hence the fixed-coarse covariance telescope is finite uniformly in
the native realization, envelope parameter, and outer acceptance rule,
at each fixed \(r>0\).

The bound still diverges as \(r\downarrow0\) for every fixed \(p>1\).
Taking \(p\downarrow1\) together with \(r\) does not furnish a fixed
\(L^{1+\varepsilon}\) estimate: the summation constant also depends
on \(p-1\), and a varying exponent has no automatic uniform-integrability
consequence. OEG's logarithmic decoder-risk bound therefore cannot
simply be combined with UC7 as though its constant were structural
independently of the core radius.

The next concrete obligation is to replace this core-dependent
fractional norm by a uniform bound paid by the native profile's full
curvature/receiving ledger, or to prove a direct overlap estimate that
uses that ledger. UC1–UC7 do not provide either conclusion.

