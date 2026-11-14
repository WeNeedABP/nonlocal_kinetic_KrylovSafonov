# Clarification of the DAF10 moment notation

Date: 2026-11-14 UTC. Author: /root/repo_setup.
This is an editorial clarification of DAF v1, Git blob
`5ab9e7347759e0ceb81538c13a290a2d068fc5f6`; that audited source is unchanged.

The intended and proved statement in DAF10 is

    E[(sup_(S<=t<=T_*) |G_(delta,l)(t,Z_t)-I|)^p]
                                  <=C_(L,C_*,p)d_j,  p>1.

The exponent lies INSIDE the expectation. It is the pth moment of the
pathwise maximum, obtained by integrating DAF9's threshold estimate.
The same convention applies to the supremum over the parameter family
described immediately after DAF10. No stronger linear first-moment
maximum estimate is claimed by this notation.
