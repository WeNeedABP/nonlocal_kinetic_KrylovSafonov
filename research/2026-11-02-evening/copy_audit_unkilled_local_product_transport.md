# Independent audit of local product transport without velocity killing

Date: 3 November 2026. Auditor: `/root/copy_current`.
Source: `entropy_unkilled_local_transport_from_critical_tail.md`, ULT1--6,
blob `103722b652dda4f0341bdd6c8e1dfa28f1956588`.
Verdict: **NO_GAP_FOUND** in its stated 1<sigma<2 auxiliary scope.

The spatial channel changes only by independent noise, with the observed
velocity Z retained. Thus the half-amplitude difference is a genuine
global Bayes-risk decrement on ONE hidden law. Its logarithmic integral
is bounded by the initial coarse risk; no localized risk monotonicity
or outgoing-shear telescope is needed.

VCW's fixed-noise convolution bound applies to the HIDDEN V under
chi_Q(Y_h) dt dP dP_noise. It is uniform in h and gives weak exponent
q=1+sigma. The first and second spatial noises and retained Z can be
adjoined without altering that marginal tail. For q>2, splitting at
L gives integral |V|^2 F<=L^2 integral F+C L^(2-q), for bounded F.
Optimization yields the exact exponent 1-2/q in ULT6. No strong
critical moment of either hidden or observed velocity is assumed.

I reconstructed the frozen transport envelope response by moving its
spatial derivative onto the SECOND independent noise. Conditional on
the hidden state and first noise, that score has mean zero. Subtracting
the fine perspective with its own cutoff gives precisely ULT7. The
remaining cutoff difference integrates to V dot grad(P chi_Q); the
ordinary first velocity moment is finite for sigma>1 and pays this
term independently of h. The cutoff is not discarded or assigned a
sign. No actual velocity stop is introduced.

ULT8 remains exact despite its coarse-output weight. Conditional on
(Y_f,Z,N'), the residual I-A has mean zero, while both b and chi_Q(Y_h)
are measurable. Hence weighted expansions give respectively
E chi(I-b)^2=E chi(I-A)^2+E chi(A-b)^2 and
E chi(2I-A-b)^2=4E chi(I-A)^2+E chi(A-b)^2. Their difference is the
displayed 4r_chi-3e_chi identity.

Cauchy--Schwarz places V on that second residual factor. The resulting
integrated bound is h^(-1) e_bar^(1/2) rbar^a with
a=(q-2)/(2q)>0, plus the bounded cutoff term. A logarithmic block of
length A costs A^(1/2) rbar(A)^(a+1/2), and a+1/2=1-1/q.
Substituting the actual MCT rate gives A^(-a) ell(A)^(1-1/q);
the dyadic sum converges. FCT on its single fixed residual law removes
ell. Every block ends before p log(1/alpha), which lies inside the
sharp logarithmic range for sufficiently small alpha at each fixed p.
The constants can therefore be independent of p as claimed.

The final result is uniform prelimit ABSOLUTE microscopic transport
control on a fixed spatial output window. It does not supply a
macroscopic current sign, remove the spatial cutoff, cover sigma<=1,
or pay an individual fixed-alpha interval down to h=0. ULT expressly
retains those limits and all other physical/copy terms.
