# Independent audit of QEC algebra and the Markov--Krein budgets

Date: 2026-10-25. Auditor: /root/phase_selection/audit_pas/audit_cantor.
Verdict: **NO GAP FOUND in the supporting identities after the explicit
QEC Fourier-convention clarification.** Both Markov--Krein bounds are
valid with their transformed weight. Neither is an original-posterior
collision estimate; the original relative-potential premise is false,
as QZM proves. FQM separately treats the full potential.

## 1. Frozen provenance and review scope

| File | SHA256 | Git blob |
|---|---|---|
| quadrant_entropy_collision_reduction_20261025c.md, original reviewed QEC | 133f5644e3ad6de5c75a2063d7f26ed4ef92a29c350a951e05b27d660c110388 | 85508bd1f4accb1d3499baa8bea20b34f72d8d06 |
| quadrant_entropy_collision_reduction_20261025c.md, convention clarified | 65eec2b16dea160c21c58003f627e5d6e76b1ce51a3d925d10e540f065284ede | faf807341c6013fa5dc2c38e04a616faedab27a6 |
| markov_krein_quadrant_negative_budget_20261025c.md (MKQ), including Section 5 | 7e7d98493afa20b73d4756b23db36a596ca1875cbde8c7b6d439c32e93a45e97 | b632d1d5609651c0a6edef6bc300daf59add6d26 |
| quadrant_zero_mode_correction_20261025c.md (QZM) | b2f35a1a9daf8ee1ae08e13b8cced8909bef0a25b94637cee0da8bc32e1bf41f | 6eb6194d5a1511fedd3bc49cd8384f38b93a59ca |

I read the complete files. QEC's original normalization was ambiguous
for a general label circumference. I requested an explicit convention,
and the author added the paragraph fixing \(M=2\pi\), integer spatial
indices, normalized spatial coefficients, and the real-line velocity
Fourier transform. The revised bytes and hash were rechecked. No formula
or mathematical scope beyond that convention changed. This audit covers
QEC1--3's exact algebra and potential formula, MKQ1--5's positive helper,
and QZM's correction. QEC4's numerical diagnostic proves no inequality.
QEC5 records a limitation of a previous absolute estimate, not an
all-functional obstruction; it is not used by these conclusions.

The primary reference was independently opened on 2026-10-25:
Jacques Faraut and Faiza Fourati, *Markov--Krein transform*, Colloquium
Mathematicum 144 (2016), 137--156, DOI 10.4064/cm6235-10-2015,
[publisher PDF](https://www.impan.pl/shop/publication/transaction/download/product/91463).
Theorem 3.2 supplies existence and uniqueness for compactly supported
input measures. Theorem 4.3(i), on page 144, supplies the order-one
density formula when the exponential logarithmic potential is locally
integrable. Those hypotheses hold here. The negative-part inequalities
below are reconstructed independently; they are not claims from that
paper.

The analysis is in the stated smooth compact-velocity scope. QEC's
collision algebra uses a radius-independent scalar source rate. Smooth
rates give literal generator variations; bounded measurable rates are
read as the corresponding integrable weak generator pairings. No
actual-law differentiability or rough limiting theorem is inferred.

## 2. Exact QEC threshold and relative energy

Use \(\widehat f(\xi)=\int e^{-i\xi v}f(v)dv\), inverse factor \(1/(2\pi)\),
and \(\Pi_n=(2\pi)^{-1}\int e^{-ina}\widehat\pi_a\,da\).
The spatial Parseval factor cancels the inverse velocity factor.
For nonzero velocity frequencies,
\[
 \widehat{|v|^\sigma}=-C_e|\xi|^{-1-\sigma},\qquad
 \widehat{\operatorname{sgn}(v)|v|^\sigma}
       =-iC_o\operatorname{sgn}\xi|\xi|^{-1-\sigma},
\]
\[
 C_e=2\Gamma(1+\sigma)\sin(\pi\sigma/2),\qquad
 C_o=2\Gamma(1+\sigma)\cos(\pi\sigma/2).
\]
The finite-part interpretation at zero is harmless on the zero-mass
velocity measures associated with \(n\ne0\). Equivalently the
conditional-negative-definite pair-power representation gives their
quadratic forms without any distributional ambiguity.

Writing \(D_{\rm loc}=\int da\,\mathbb E_{\pi_a\otimes\pi_a}|V-W|^\sigma\)
and \(D_{\rm glob}=\mathbb E_{\bar\pi\otimes\bar\pi}|V-W|^\sigma\),
the exact relation is
\[
 E_{\rm rel}=(M D_{\rm glob}-D_{\rm loc})/C_e .
\]
It is nonnegative by its Fourier formula. It and the quadrant energy
have moment-paid endpoints because \(0\le E_{\rm quad}\le2E_{\rm rel}\)
and each physical pair-power term is bounded by
\(C_\sigma(M+\sqrt{MM_2})\). Subtracting the global posterior removes the
spatial zero mode. It does not impose zero global velocity mean.

With Hilbert multiplier \(-i\operatorname{sgn}n\), the odd Hilbert
pairing has multiplier
\(-C_o\operatorname{sgn}n\operatorname{sgn}\xi|\xi|^{-1-\sigma}\).
For \(P_h\) equal to one half of that physical pairing, the mixture
\[
 M D_{\rm glob}-D_{\rm loc}+\frac{2C_e}{C_o}P_h
\]
has, after division by \(C_e\), precisely QEC's quadrant multiplier.
Thus the stated threshold is exactly
\(2C_e/C_o=2\tan(\pi\sigma/2)\), with the factor two arising from the
definition of \(P_h\).

At constant mass and shifted mean zero,
\(\partial_\tau\Pi_n=mn\partial_\xi\Pi_n\).
Integration by parts gives exactly QEC2.1. At \(\xi=0\),
\(\Pi_n=O(\xi)\), so the boundary is \(O(|\xi|^{1-\sigma})\to0\);
the derivative weight is locally integrable for \(0<\sigma<1\).
The sign is favorable on the opposite-frequency quadrants. For general
circumference one must retain the physical wavenumber \(2\pi n/M\) and
the appropriate energy normalization, as the revised source now notes.

## 3. Scalar collision algebra and the CDF/Hilbert sign

Let \(L_0\) have symbol \(-c_\sigma|\xi|^\sigma\). The forward scalar
source tangent is \(L_0(a\pi)\), not \(aL_0\pi\).
Differentiating the quadratic form therefore gives
\[
 E'_{\rm coll}=-2c_\sigma\int a(a,v)\pi_a(v)U(a,v)\,dv\,da,
\]
where \(U=|D_v|^{-1}P_{\rm quad}\pi\) and the spatial zero mode of
\(P_{\rm quad}\) is zero. This retains the source dependence exactly.
The unweighted pairing \(\int\pi U\) is nonnegative, so splitting
\(a=\lambda+(a-\lambda)\) gives QEC3.3 with the stated factor
\(2c_\sigma(\Lambda-\lambda)\).

The inverse \(|D_v|^{-1}\) kernel on a zero-mass measure is
\(-\log|v|/\pi\). Also
\[
 (-i\operatorname{sgn}\xi)|\xi|^{-1}
       =1/(i\xi),
\]
so the velocity Hilbert transform followed by \(|D_v|^{-1}\) is the
velocity antiderivative, up to the constant killed by the spatial
Hilbert transform. Therefore
\[
 U(a,v)=\frac{L_a(v)-\bar L(v)}{\pi}+H_aF_a(v).
\]
The sign in front of \(H_aF_a\) is positive. Direct multiplication of
its Fourier symbols gives
\(-\operatorname{sgn}n\operatorname{sgn}\xi/|\xi|\), exactly the
second part of the quadrant potential.

For smooth compact data, the zero-mass cancellation makes the velocity
frequency integral at zero legitimate even if the nonconstant source
has nonzero spatial Fourier coefficients at \(\xi=0\). The rate stays
inside \(\widehat{a\pi}\), and no arbitrary radial source symbol is
being factored out. The full-tail even cusp cannot be used separately
as an unrenormalized generator test; the relative Fourier calculation
is the applicable one here.

## 4. The spatial strip identity

Fix \(v\). For the stated Hilbert convention, the function
\(-HF+iF\) has only positive spatial modes and constant \(i\bar F\):
the multiplier on a positive mode is \(2i\), and on a negative mode it
is zero. Smoothness gives absolute convergence sufficient to multiply
Fourier series and exponentiate. Thus the constant coefficient of
\[
 Z=\exp(-\pi HF+i\pi F)
\]
is \(e^{i\pi\bar F}\). Taking imaginary parts proves exactly
\[
 \int_0^M e^{-\pi HF}\sin(\pi F)\,da=M\sin(\pi\bar F).
\]
All integrands are nonnegative because \(0\le F\le1\).
This is a signed analytic identity, not an \(L^\infty\) Hilbert estimate.
It remains valid if some CDF values are zero or one.

## 5. The transformed density and the relative bound

For each smooth compact density, \(L_a\) is continuous and bounded on
compact velocity sets: the local logarithmic singularity is integrable
against a bounded density. Hence \(e^{L_a}\) is locally integrable,
which is the additional hypothesis in the cited density theorem.
At order one that theorem and the Stieltjes boundary formula give
\[
 \nu_a(v)=\frac1\pi e^{L_a(v)}\sin(\pi F_a(v)),\qquad \int\nu_a(v)dv=1.
\]
The formula using the upper tail in the paper agrees with this formula
because the input is atom-free and
\(\sin(\pi(1-F))=\sin(\pi F)\). The same reasoning applies to the
global posterior and its transform
\(\nu_{\rm glob}=\pi^{-1}e^{\bar L}\sin(\pi\bar F)\).

Put \(A=e^{-\pi HF}\sin(\pi F)\). Where \(0<F<1\),
\[
 e^{-\pi U}=\frac{e^{\bar L}A}{\pi\nu_a}.
\]
For nonnegative \(x,y\), the elementary maximum of
\(x\log(y/x)\) over \(0<x\le y\) is \(y/e\).
Using \(x=\nu_a\), \(y=e^{\bar L}A/\pi\), and
\(U_-=\pi^{-1}[\log(y/x)]_+\), one obtains
\[
 \int da\,\nu_a(v)U_-(a,v)
 \le\frac{e^{\bar L(v)}}{\pi^2e}\int A(a,v)da
 =\frac{M}{\pi e}\nu_{\rm glob}(v).
\]
Integration in \(v\) proves
\[
 \int da\,dv\,\nu_a(v)U_-(a,v)\le\frac{M}{\pi e}.
\]
At endpoint CDF values, \(\nu_a=A=0\); the weighted inequality has its
direct zero interpretation. Approximation or restriction and Fatou
also handles these points. No spatial frequency or density bound enters
the final constant.

## 6. The full-potential variant and its exact first-moment constant

For \(U_{\rm full}=L_a/\pi+HF_a\), the ratio becomes
\[
 e^{-\pi U_{\rm full}}=\frac{A}{\pi\nu_a}.
\]
The same elementary inequality and strip identity yield
\[
 \int da\,\nu_a(U_{\rm full})_-
             \le\frac{M}{\pi^2e}\sin(\pi\bar F).
\]
For any real \(c\), use \(\sin(\pi p)\le\pi p\) to the left of \(c\)
and \(\sin(\pi p)\le\pi(1-p)\) to the right. The two tail integral
identities then give
\[
 \int_{\mathbb R}\sin(\pi\bar F(v))dv
       \le\pi\,\mathbb E_{\bar\pi}|V-c|,
\]
and hence precisely
\[
 \int da\,dv\,\nu_a(U_{\rm full})_-
       \le\frac{M}{\pi e}\mathbb E_{\bar\pi}|V-c|.
\]
This bound is consistent with FQM: on its scaled sequence the
right-hand side at \(c=0\) tends to zero, while the negative part
weighted by the original posterior diverges. The weights differ.

## 7. The zero-mode correction and final limitations

QZM's centered three-bump family has weights
\(p_j=1/3+\delta r_j\cos a\), \(r=(-1/2,1,-1/2)\).
The zero sum and centered first moment are exact. On branch \(j\),
\[
 L_a-\bar L=\delta r_j\cos a\,\log(1/\varepsilon)+O(1),
 \qquad HF_a=\delta\sin a\,R_\varepsilon(v)=O(1).
\]
The remainders are uniform on bump supports. Integrating the negative
part thus gives a strictly positive constant times
\(\log(1/\varepsilon)\), with bounded moments. With the rate
\(a_0-\kappa\cos a\,r(v)\), direct expansion and
\(\int_0^{2\pi}\cos^2a\,da=\pi\) give the coefficient
\[
 \sum_jr_j^2[a_0\delta^2-\kappa\delta/3],
\]
which is negative for \(\delta<\kappa/(3a_0)\).
Thus the relative original-weight premise fails at every strict
contrast. Retaining \(\bar L/\pi\) instead gives the positive leading
coefficient \(p_j/\pi\) in this particular family; deleting the
zero mode was not harmless. FQM's different modulation construction
is required for the later full-potential failure.

The QEC normalization clarification resolves the only issue found in
this supporting-algebra review. MKQ's transformed-weight inequalities
are proved, but no universal comparison \(\pi_a\le C\nu_a\) follows;
even two-atom inputs and their continuous beta-type transforms show why
such a substitution is unjustified. The QEC and MKQ original-measure
questions printed as open are historical research questions, subsequently
answered negatively by QZM and FQM in their stated scopes. Neither the
positive transformed estimates nor the negative instantaneous examples
settle the time-integrated actual-law mechanism or the target theorem.
