# Aggregate accepted and rejected annular jumps in the reverse entropy boundary

Date: 2026-11-02. Author: /root/rank_source; the scalar identity was
also independently derived by /root and /root/direct_contact.
Status: exact auxiliary refinement of RBE; independent audit requested.
It pays the actual category-coin distinction but retains the critical
logarithmic scale for a fixed source category.

## ARE1. One physical annulus and its true thinning

Work on the selected EOS feedback law, with actual annular phase-jump
intensity k(t,x,v,w)nu(dw)dt on a fixed finite annulus A. Retain a
constant even source subrow j(w)nu(dw)dt with 0<j(w)<=k on A. In the
usual constant-category construction j is a positive constant on A.
The category is formed by an independent uniform coin at each actual
annular phase jump, accepted with probability

                   p(t,x,v,w)=j(w)/k(t,x,v,w).           (ARE1)

The coins do not affect the underlying phase path. They are revealed
only at their jumps. For the unit exponential-age label T_h, acceptance
adds c=1/h and rejection adds zero.

Write a=a_h(t,x,u(t,x)) for the ordinary incoming mean on the whole
graph. Apply SRG to the actual ALL-annular jump times, not only to the
accepted category. They are finite activity, with bounded predictable
intensity. The canonical temporal right germ is then a phase function
g=g_h^A(t,x,u(t,x)+w) on the all-annular postjump measure.

Both accepted and rejected categories inherit this same g. One way
to see this is that the all-annular pathwise germ identity holds at
every annular jump outside one expected-count null set; thinning it
cannot add exceptional jumps. Equivalently the current category coin
is independent of the phase path, and the post-phase germ reads no
current category label. The actual pre-source trace a is paid at all
annular jumps by predictable compensation, as in SRG6.

The tag itself still jumps by c only at accepted births. The conditional
postjump tag mean on that accepted source is a+c. That mean is NOT
declared equal to g.

## ARE2. The rejected jumps supply a real convex cost

Use D_Phi(x||y)=Phi(x)-Phi(y)-Phi'(y)(x-y), for a differentiable
convex entropy Phi on the nonnegative half-line. RBE gives, per accepted
source, the contribution

                 D_Phi(a+c||a)-D_Phi(a+c||g).

At a rejected annular phase jump the actual tag has no jump. The same
reverse Ito formula puts its nonnegative dissipation
D_Phi(a||g) into R_non. Consequently the combined annular contribution,
after the TRUE marked compensation, is exactly

 j[D_Phi(a+c||a)-D_Phi(a+c||g)]
                         -(k-j)D_Phi(a||g).             (ARE2)

This uses an actual part of the non-source dissipation, not an invented
comparison population. All remaining convex dissipation retains its
nonpositive sign in the entropy identity.

## ARE3. Exact completion and optimal scalar envelope

Set m=a+p c. Direct expansion gives the identity

 ARE2 = j c[Phi'(g)-Phi'(a)]-k D_Phi(a||g)
      = k[D_Phi(a+p c||a)-D_Phi(a+p c||g)].              (ARE3)

Thus, with no estimate on the actual receiving germ,

                  ARE2<=k D_Phi(a+p c||a).              (ARE4)

The upper envelope is attained at g=a+p c whenever Phi is strictly
convex. This is the Bregman barycenter of the two actual tag values
a and a+c, with their true rejection/acceptance probabilities.
It is not the accepted-source value a+c unless p=1.

The identity can first be used with bounded velocity/source/time
localization and integrable convex terms. Positive truncation of the
nonnegative dissipations then retains its inequality in the extended
entropy balance. No unproved absolute integrability of a signed
infinite small-mark sum is required; A is a fixed finite annulus.

## ARE4. The logarithmic scale remains

For Phi(a)=(1+a)log(1+a)-a,

 D_Phi(a+d||a)=(1+a+d)log(1+d/(1+a))-d
                <=d log(1+d/(1+a))<=d log(1+d).         (ARE5)

Hence the annular envelope is at most

                     j c log(1+p c).                   (ARE6)

For fixed p>0 and c=1/h, its critical size is still
j h^(-1)log(1/h). Already the scalar choice a=0 attains that leading
order in ARE4. The improvement compared with ignoring rejected jumps
is of order (j/h)log p, not removal of the leading logarithm.
For an h-dependent a_h no uniform pointwise asymptotic is being
asserted; the exact envelope and its scalar saturating test are what
establish this limitation.

For a constant source row j=theta on A, its source rate is
lambda_theta=theta nu(A). Merely taking theta=theta_h very small does
not remove the issue after normalizing the tag to have order-one
mean. The normalized jump is c_h=1/(h lambda_theta), while

              p_h c_h=1/[h k(t,x,u,w)nu(A)],            (ARE7)

which is independent of theta_h. The coefficient j c_h is likewise
1/[h nu(A)]. Thus the same logarithmic envelope remains. Without that
normalization the source mass itself vanishes, changing the entropy
comparison being studied. An h-dependent thinning is not a free
improvement of the fixed-mass argument.

## ARE5. Exact remaining obligation

This refinement keeps the common actual phase germ across the source
and residual colors and uses all their available convex dissipation.
It neither proves a pressure/source phase-overlap theorem nor excludes
the scalar optimizer g=a+p/h. To cancel the critical source logarithm
one still needs information tying the actual receiving germ to the
kinetic source continuation, beyond category independence alone.

Dependencies: EOS/SRG for the common all-annular phase germ; ABR's
actual independent-at-jump thinning; RTP/RCT for the temporal trace;
RBE for the reverse entropy identity. The scalar algebra ARE3--7 is
displayed in full above.
