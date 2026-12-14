# Independent audit of the actual posterior-pair Fisher identity

Date: 23 November 2026 UTC. Auditor: /root.
Status: PASS, with the current comparison still open.

Reviewed PFD37, notes/challenge_actual_posterior_pair_fisher_defect.md,
exact Git blob 0a41d8a227e676702e62adc39c707ef93e7b151f.

Gaussian differentiation gives the stated directional mean and covariance
identities for the original base and colored posterior at the same output.
The pair moment includes both conditional variances, not only the distance
between their means. Integration by parts uses the literal density
W=P*R^p, whose logarithmic derivative is s+p*d. Substitution therefore
gives exactly V=p*J_pair+p*int W*s.d-2p*int W*tr(C_pi), with all signs
and factors as in P8.

The base score and covariance budgets each follow from the same Gaussian
own-noise decomposition. Their sum before multiplying by R^p integrates
to M*tr(L^T*Gamma^-1*L); R<=G_max gives the stated B0. The cross term is
bounded by sqrt(p*B0*V/(1-p)). For p<=1/2, Young's inequality gives the
explicit C_eta=2+1/(2*eta). Both constants in P12 follow by taking
eta=1/2; the two inequality directions were checked independently.

The colored integrability argument is valid without source moments:
g<=G_max^p*g^(1-p), followed by conditional Holder, gives P13. A second
Holder step gives the exact exponential own-noise estimate P14. For a
fixed p>0 this controls all quadratic posterior-noise moments. Compact
restrictions of the original measure converge locally with every needed
Gaussian derivative. Their distant output contributions are uniformly
small by tightness of the original P and the restricted-set version of
P13. Exponential own-noise tails supply uniform integrability in the
remaining noise coordinate. Thus the exact identity, not merely a Fatou
bound, passes to an arbitrary finite original prior.

The bridge entropy in P15 uses the same joint measure nu(dz)K(y-z)a(y)dy.
The Gaussian exponential test at parameter 1/4 gives P16. Conditioning
that measure on the output yields exactly W*q_y, so the posterior mean
bound and the original base-noise moment give P17. A bare logarithm of
the source rarity is not substituted for the source-centered Gaussian
entropy. The extended-inequality qualification when that entropy is
infinite is appropriate.

The result is an analytic same-prior identity and a uniform Cp defect
comparison. It does not construct two physical histories and does not
prove that any selected physical current pays the pair moment. Those
scope limits are necessary and are stated correctly in the source.
