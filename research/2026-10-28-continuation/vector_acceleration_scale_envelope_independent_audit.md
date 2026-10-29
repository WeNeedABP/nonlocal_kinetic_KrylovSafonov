# Independent audit of the vector-acceleration scale envelope

Date: 2026-10-28. Auditor: /root/lph_audit.
Source: `vector_acceleration_scale_envelope_holder.md`, Git blob
`8605945fb6580e33d0adf6ab6ff32605d488bbdf`.
Verdict: **NO GAP FOUND**, importing the separately audited VAP3--5,
QPU/LSP and DMT mechanisms. The parameter calculus and exact supremum
below were independently reconstructed.

Let m be the minimum of |a+q1 t+u| on 0<=t<=1, |u|<=1, and put

    rho_sigma(m)=inf_(0<r<=1) [r^(1-sigma)+m r^-sigma].

Under the total original-cylinder rescaling,

    a_r=(a+q1 t0+v01)/r,  q_r=q r^(sigma-1),  m<=r|a_r|.

For each r, the defining infimum gives

    rho_sigma(m) r^(sigma-1)<=1+m/r<=1+|a_r|.

Thus the source's condition |q_perp|<=B(|q1|+rho_sigma(m)) gives
|q_perp,r|<=B(1+|a_r|+|q1,r|) for every positive sigma. This is the
exact hypothesis needed for the bounded-full-parameter versus unbounded
longitudinal/finite-transverse-ratio dichotomy. Both subsequent raw-law
arguments use the all-order DMT estimate, so no hidden sigma>=1
restriction remains.

For the minimization, differentiate

    F(r)=r^-sigma(r+m),
    F'(r)=r^(-sigma-1)[(1-sigma)r-sigma m].

For sigma>=1 it is nonincreasing and the minimum is 1+m. For sigma<1
and m>0 the interior minimum occurs at r*=sigma m/(1-sigma), when
r*<=1. Substitution gives

    F(r*)=m^(1-sigma)/[sigma^sigma(1-sigma)^(1-sigma)].

Otherwise the minimum is 1+m at r=1. The two formulas coincide at
m=(1-sigma)/sigma. For subcritical m=0 the infimum is zero as r tends
to zero. At m=0 and sigma>=1 it is instead one, as the source states.

The exact supremum identity is also correct. Divide
|q_perp,r|/(1+|a_r|+|q1,r|) by r^(sigma-1) in numerator and
denominator. Minimizing its phase-speed term over the compact original
center set yields

    |q_perp|/[|q1|+r^(1-sigma)+m r^-sigma].

Taking the supremum over r gives exactly
|q_perp|/(|q1|+rho_sigma(m)). Zero-numerator and zero-denominator
conventions agree with the direct supremum, including the subcritical
case q1=m=0. This is exact characterization of bounded affine-cone
size of the entire original-center blowup family. It is not asserted
to be a necessary condition for Holder regularity by other methods.

Since rho_sigma(m)>=m, the new criterion contains VAC. In the
subcritical small-positive-gap regime it permits transverse size
comparable to m^(1-sigma), a strict enlargement over m. At zero gap
it still requires |q_perp|<=B|q1|. For sigma>=1, m<=|a| and
|a|<=1+|q1|+m prove equivalence up to a factor two in B with VAP's
affine cone. The scope and claimed novelty are therefore accurate.

The source preserves the exact classical solution class and only the
displayed coefficient arguments. Its deduction imports the existing
specific killed-Q identification and tag contradiction, rather than
substituting a weak or Markov-projected limit. The unrestricted
transverse-dominant case and the unrestricted original target remain
unresolved.
